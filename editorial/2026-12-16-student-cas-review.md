# 2026-12-16 JST　UKVisaFolio 日次制作記録

対象は 2026-11-18-student-cas-checklist-draft.md。main の基準コミットは ade1fc1e56a2d9b9026546cbee957befbbd58ed2。12月16日の通常枠は公開済み・合格登録済みともに0件。直近の通常枠は12月14日のヘルスケア。

日本語、韓国語、英語、ヒンディー語、台湾向け繁體中文の各版で AI レビューを実施。表現、出典、重複、制作基準の4項目は各版 PASS。出典確認日は2026-12-16。作業ブランチで全版 draft の保存内容を照合済み。main 登録は全版保留。自動公開前にサイトマップの生成処理を修正してビルドを検証する必要がある。実際の公開日が変わる場合は全版の日付を再確認する。

Drive の Requirements では日英の学生ビザ単独文書は検索に表示されず、同じ要件を収録した台帳の Documents と Documents (日本語) の58行目を照合。英国側は https://www.gov.uk/student-visa/course と https://www.gov.uk/student-visa/money および https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-student の ST 7、ST 12 を確認。品質比較は12月1日の婚約者記事5版と12月4日の配偶者記事日本語版。

## 公開前の確認が残るURL

未公開のため記事本文、一覧の time、canonical、lastmod の実際の生成結果と本番反映は未確認。以下は既存の生成規則から求めた予定URL。

- https://ukvisafolio.com/articles/2026-11-18-student-cas-checklist
- https://ukvisafolio.com/ko/articles/2026-11-18-student-cas-checklist
- https://ukvisafolio.com/en/articles/2026-11-18-student-cas-checklist
- https://ukvisafolio.com/hi/articles/2026-11-18-student-cas-checklist
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-student-cas-checklist

## main に保存された sitemap.xml との照合

https://ukvisafolio.com/sitemap.xml と https://ukvisafolio.com/articles/2026-11-18-health-cos-sponsor-record-checklist はウェブ取得ツールからアクセス不可。以下は本番の欠落を示すものではない。

公開記録があり、保存版の loc にないURLは25件。公開ジョブは記事原稿だけをコミットするため、保存版と配信版は異なる可能性がある。

- https://ukvisafolio.com/articles/2026-11-18-fiance-marriage-delay-extension
- https://ukvisafolio.com/articles/2026-11-18-health-cos-sponsor-record-checklist
- https://ukvisafolio.com/articles/2026-11-18-skilled-processing-time-start-date
- https://ukvisafolio.com/articles/2026-11-18-unmarried-relationship-photos-number
- https://ukvisafolio.com/articles/2026-11-18-unmarried-without-joint-bank-account
- https://ukvisafolio.com/ko/articles/2026-11-18-fiance-marriage-delay-extension
- https://ukvisafolio.com/ko/articles/2026-11-18-health-cos-sponsor-record-checklist
- https://ukvisafolio.com/ko/articles/2026-11-18-skilled-processing-time-start-date
- https://ukvisafolio.com/ko/articles/2026-11-18-unmarried-relationship-photos-number
- https://ukvisafolio.com/ko/articles/2026-11-18-unmarried-without-joint-bank-account
- https://ukvisafolio.com/en/articles/2026-11-18-fiance-marriage-delay-extension
- https://ukvisafolio.com/en/articles/2026-11-18-health-cos-sponsor-record-checklist
- https://ukvisafolio.com/en/articles/2026-11-18-skilled-processing-time-start-date
- https://ukvisafolio.com/en/articles/2026-11-18-unmarried-relationship-photos-number
- https://ukvisafolio.com/en/articles/2026-11-18-unmarried-without-joint-bank-account
- https://ukvisafolio.com/hi/articles/2026-11-18-fiance-marriage-delay-extension
- https://ukvisafolio.com/hi/articles/2026-11-18-health-cos-sponsor-record-checklist
- https://ukvisafolio.com/hi/articles/2026-11-18-skilled-processing-time-start-date
- https://ukvisafolio.com/hi/articles/2026-11-18-unmarried-relationship-photos-number
- https://ukvisafolio.com/hi/articles/2026-11-18-unmarried-without-joint-bank-account
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-fiance-marriage-delay-extension
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-health-cos-sponsor-record-checklist
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-skilled-processing-time-start-date
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-unmarried-relationship-photos-number
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-unmarried-without-joint-bank-account

## lastmod が欠けている保存版の全URL

70件中70件。重複、.html 付き、下書きとのURL一致はいずれも0件。scripts/build_articles.py は loc のみを書き出し、scripts/stage_vercel.py に lastmod の追加処理はない。

- https://ukvisafolio.com/
- https://ukvisafolio.com/family
- https://ukvisafolio.com/documents
- https://ukvisafolio.com/guides
- https://ukvisafolio.com/methods
- https://ukvisafolio.com/apps
- https://ukvisafolio.com/stratovisa
- https://ukvisafolio.com/articles
- https://ukvisafolio.com/articles/2026-10-27-spouse-diy-options
- https://ukvisafolio.com/articles/2026-11-01-spouse-bank-balance-evidence
- https://ukvisafolio.com/articles/2026-11-04-spouse-application-steps
- https://ukvisafolio.com/articles/2026-11-04-stratovisa
- https://ukvisafolio.com/articles/2026-11-17-fiance-six-month-timeline
- https://ukvisafolio.com/articles/2026-11-17-spouse-accommodation
- https://ukvisafolio.com/articles/2026-11-17-spouse-application-guide
- https://ukvisafolio.com/articles/2026-11-17-spouse-diy-preparation
- https://ukvisafolio.com/articles/2026-11-17-spouse-working-after-grant
- https://ukvisafolio.com/articles/2026-11-18-fiance-previous-divorce-evidence
- https://ukvisafolio.com/articles/2026-11-18-unmarried-two-years-without-cohabitation
- https://ukvisafolio.com/articles/2026-12-04-spouse-employer-name-change
- https://ukvisafolio.com/articles/2026-10-29-spouse-japanese-civil-documents
- https://ukvisafolio.com/articles/2026-10-29-spouse-certified-translations
- https://ukvisafolio.com/articles/2026-10-31-spouse-processing-time
- https://ukvisafolio.com/articles/2026-pound29000
- https://ukvisafolio.com/articles/2026-10-25-spouse-documents-japan
- https://ukvisafolio.com/articles/2026a1a2
- https://ukvisafolio.com/articles/2026tb
- https://ukvisafolio.com/articles/2026yen
- https://ukvisafolio.com/en/
- https://ukvisafolio.com/en/family
- https://ukvisafolio.com/en/documents
- https://ukvisafolio.com/en/guides
- https://ukvisafolio.com/en/methods
- https://ukvisafolio.com/en/apps
- https://ukvisafolio.com/en/stratovisa
- https://ukvisafolio.com/en/articles
- https://ukvisafolio.com/en/articles/2026-11-17-spouse-accommodation
- https://ukvisafolio.com/en/articles/2026-11-17-spouse-diy-preparation
- https://ukvisafolio.com/en/articles/2026-11-18-fiance-previous-divorce-evidence
- https://ukvisafolio.com/en/articles/2026-11-18-unmarried-two-years-without-cohabitation
- https://ukvisafolio.com/hi/
- https://ukvisafolio.com/hi/family
- https://ukvisafolio.com/hi/documents
- https://ukvisafolio.com/hi/guides
- https://ukvisafolio.com/hi/methods
- https://ukvisafolio.com/hi/apps
- https://ukvisafolio.com/hi/stratovisa
- https://ukvisafolio.com/hi/articles
- https://ukvisafolio.com/hi/articles/2026-11-17-spouse-accommodation
- https://ukvisafolio.com/hi/articles/2026-11-17-spouse-diy-preparation
- https://ukvisafolio.com/hi/articles/2026-11-18-fiance-previous-divorce-evidence
- https://ukvisafolio.com/hi/articles/2026-11-18-unmarried-two-years-without-cohabitation
- https://ukvisafolio.com/zh-tw/
- https://ukvisafolio.com/zh-tw/family
- https://ukvisafolio.com/zh-tw/documents
- https://ukvisafolio.com/zh-tw/guides
- https://ukvisafolio.com/zh-tw/methods
- https://ukvisafolio.com/zh-tw/apps
- https://ukvisafolio.com/zh-tw/stratovisa
- https://ukvisafolio.com/zh-tw/articles
- https://ukvisafolio.com/zh-tw/articles/2026-11-17-spouse-accommodation
- https://ukvisafolio.com/zh-tw/articles/2026-11-17-spouse-diy-preparation
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-fiance-previous-divorce-evidence
- https://ukvisafolio.com/zh-tw/articles/2026-11-18-unmarried-two-years-without-cohabitation
- https://ukvisafolio.com/ko/
- https://ukvisafolio.com/ko/articles
- https://ukvisafolio.com/ko/articles/2026-11-17-spouse-accommodation
- https://ukvisafolio.com/ko/articles/2026-11-17-spouse-diy-preparation
- https://ukvisafolio.com/ko/articles/2026-11-18-fiance-previous-divorce-evidence
- https://ukvisafolio.com/ko/articles/2026-11-18-unmarried-two-years-without-cohabitation
