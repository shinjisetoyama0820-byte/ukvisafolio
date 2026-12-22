import json
import unittest
from unittest.mock import patch
import prepare_editions as g
from publish_reviewed_articles import choose, due_day
from datetime import datetime
from pathlib import Path

class ReviewTest(unittest.TestCase):
    def test_reject_non_official(self):
        with self.assertRaises(ValueError):g.read_page("https://www.gov.uk.example.org/unsafe")
    def test_all_markets_have_approved_offers(self):
        records=list(g.article_files())
        for code in g.EDITIONS:
            text=g.offer(records,code)
            self.assertIn("[[STRATOVISA_OFFER]]",text)
            self.assertIn("35",text)
    def test_no_model_if_queued(self):
        day=datetime.now(g.JST).date().isoformat()
        records=[(g.COLLECTION/lang/"test.md", dict(date=day,lang=lang,status="published"),"") for lang in g.EDITIONS]
        with patch.object(g,"article_files",return_value=records), patch.object(g,"ask",side_effect=AssertionError):
            g.main()
    def test_drafts_only_after_20(self):
        day=datetime.now(g.JST)
        meta=dict(date=day.date().isoformat(),status="draft",title="test",description="test",source_url=g.BASE+"test",last_verified_at="today",**dict.fromkeys(g.QA_FIELDS,"PASS"))
        data=[(g.COLLECTION/("2026-12-23-spouse-example.md"),dict(meta,lang=code),"") for code in g.EDITIONS]
        self.assertFalse(choose(data,due_day(day.replace(hour=19)),False))
        self.assertEqual(len(choose(data,due_day(day.replace(hour=20)),False)),5)
        data[1][1]["qa_citation"]="FAIL"
        self.assertEqual(len(choose(data,due_day(day.replace(hour=20)),False)),4)
    def test_held_if_invention(self):
        with patch.object(g,"sources",return_value={}),patch.object(g,"ask",return_value={}):
            with self.assertRaises(ValueError):
                g.generate(dict(route="spouse",question="example"),"en",[],"","2026-12-23")

    def test_missing_price(self):
        from editorial_quality import facts
        d=dict(body="Fee £2,333",description="test",title="test",stratovisa_intro="Example")
        with self.assertRaises(ValueError):facts(d,{"url":"£2,334"})
        facts(d,{"url":"£2,333"})
    def test_only_one_public_topic(self):
        day=datetime.now(g.JST)
        meta=dict(date=day.date().isoformat(),status="draft",title="test",description="test",source_url=g.BASE+"test",last_verified_at="today",**dict.fromkeys(g.QA_FIELDS,"PASS"))
        data=[(g.COLLECTION/("2026-12-23-spouse-"+suffix+".md"),dict(meta,lang="ja"),"") for suffix in ("first","second")]
        self.assertEqual(len(choose(data,day.date(),False)),1)
