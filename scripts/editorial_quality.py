import unicodedata
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import URLError
import re,json
DISCLAIMERS={
"ja":"Stratovisa は書類整理ツールであり、移民アドバイザーではありません。申請資格の判断や移民に関する助言は行いません。書類の要件はすべて GOV.UK の公開ガイダンスに基づいています。",
"ko":"Stratovisa는 서류 정리 도구이며 이민 자문 기관이 아닙니다. 신청 자격을 판단하거나 이민 관련 조언을 제공하지 않습니다. 모든 서류 요건은 GOV.UK의 공개 지침을 바탕으로 합니다.",
"en":"Stratovisa is a document organisation tool, not an immigration adviser. It does not assess eligibility or give immigration advice. All document requirements are based on published GOV.UK guidance.",
"hi":"Stratovisa दस्तावेज़ व्यवस्थित करने का साधन है, इमिग्रेशन सलाहकार नहीं। यह आपकी पात्रता तय नहीं करता और इमिग्रेशन संबंधी सलाह नहीं देता। दस्तावेज़ों से जुड़ी सभी शर्तें GOV.UK के सार्वजनिक मार्गदर्शन पर आधारित हैं।",
"zh-tw":"Stratovisa 是文件整理工具，並非移民顧問。我們不判斷申請資格，也不提供移民建議。所有文件要求均以 GOV.UK 公開指引為依據。"}
LOCALE={"ja":("ja","JP"),"en":("en","GB"),"ko":("ko","KR"),"hi":("hi","IN"),"zh-tw":("zh-TW","TW")}
PHRASES={
"spouse":["イギリス 配偶者ビザ","UK spouse visa","영국 배우자 비자","यूके स्पाउस वीज़ा","英國配偶簽證"],
"fiance":["イギリス 婚約者ビザ","UK fiancé visa","영국 약혼자 비자","यूके मंगेतर वीज़ा","英國未婚夫妻簽證"],
"unmarried":["イギリス 未婚パートナービザ","UK unmarried partner visa","영국 미혼 파트너 비자","यूके अनमैरिड पार्टनर वीज़ा","英國未婚伴侶簽證"],
"skilled":["イギリス 就労ビザ","UK skilled worker visa","영국 취업 비자","यूके स्किल्ड वर्कर वीज़ा","英國技術工作簽證"],
"health":["イギリス 医療従事者ビザ","UK health and care worker visa","영국 의료 종사자 비자","यूके हेल्थ एंड केयर वीज़ा","英國醫療與照護工作簽證"],
"student":["イギリス 学生ビザ","UK student visa","영국 학생 비자","यूके स्टूडेंट वीज़ा","英國學生簽證"]}
def phrasing(route,code):
    locale,market=LOCALE[code]
    query=PHRASES[route][list(LOCALE).index(code)]
    params=urlencode(dict(client="firefox",q=query+" ",hl=locale,gl=market))
    try:
        with urlopen("https://suggestqueries.google.com/complete/search?"+params,timeout=7) as r:
            terms=[t[:85] for t in json.load(r)[1] if isinstance(t,str)]
        if terms:return terms[:7]
    except (URLError,TimeoutError,IndexError,ValueError,KeyError,TypeError):
        pass
    print("No live autocomplete suggestions for",code,"using editorial vocabulary")
    return [query]

def guard(d,code):
    text=d["body"]
    plain=re.sub(r"https?://[^) ]+","",text)
    script={"ja":r"[ぁ-んァ-ン]","en":r"[a-zA-Z]","ko":r"[가-힣]","hi":r"[\u0900-\u097f]","zh-tw":r"[\u4e00-\u9fff]"}
    if len(re.findall(script[code],plain))<len(plain)*(.12 if code=="ja" else .30):
        raise ValueError("Wrong language for intended market")
    if code!="ja" and re.search("[ぁ-んァ-ン]{3}",plain):
        raise ValueError("Untranslated Japanese")
    if len(set(re.findall(r"^### (.+)",text,re.M)))<2 or len(set(re.findall(r"^## (.+)",text,re.M)))<4:
        raise ValueError("Repetitive headings")
    if any(re.search(r"(?i)https?://|<|\]\(|\[.*?\]|[\r\n]",d[k]) for k in ("title","description","keyword")):
        raise ValueError("Invalid metadata")
    if re.search(r"(?i)stratovisa|OISC|(?<!\w)tabidachi|SPECIALOFFER",text):
        raise ValueError("Keep all promotion out of body")
    if re.search(r"(?i)\]\((?!https://www\.gov\.uk/)|!\[|^---|^\s*# ",text,re.M):
        raise ValueError("Use only ordinary Markdown with GOV.UK references")
    if not re.search(r"^## ",text,re.M) or len(text.split("## ")[0].strip())<35:
        raise ValueError("Start with a direct answer before any headings")
    if re.search(r"(?i)\b(?:guaranteed approval|guarantee a visa|you qualify)\b|必ず取得|絶対に許可|確実に取得",plain):
        raise ValueError("No guarantee or eligibility decisions")
    if any(len(s)>80 and plain.count(s)>1 for s in plain.split("\n") if s):
        raise ValueError("Repeated paragraph")

def facts(d,pages):
    """Block novel fee or income figures, even if a review overlooks one."""
    text=unicodedata.normalize("NFKC",d["body"]+"\n"+d["description"]+"\n"+d["title"])
    evidence=unicodedata.normalize("NFKC"," ".join(pages.values())).replace(",","")
    for token in re.findall(r"(?:£|GBP\s*)(\d[\d,]*(?:\.\d+)?)|(\d[\d,]*(?:\.\d+)?)\s*(?:ポンド|英鎊|파운드|pounds|पाउंड)",text,re.I):
        amount="".join(token).replace(",","").rstrip(".")
        if not re.search(r"(?<!\d)"+re.escape(amount)+r"(?!\d)",evidence):
            raise ValueError("Unsupported GBP figure. Omit the unverified amount.")
    for url in set(re.findall(r"\]\(([^)]+)\)",d["body"])):
        if url not in pages:raise ValueError("Unknown source")
    if re.search(r"(?i)https?://|[\[\]<>]|[\r\n]",d["stratovisa_intro"]):
        raise ValueError("One plain introduction paragraph only")
