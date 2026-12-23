import unittest
from datetime import date, datetime
from publish_reviewed_articles import COLLECTION, JST, choose, due_day


class PublicationTests(unittest.TestCase):
    day = date(2026, 12, 15)

    def records(self):
        meta = dict(status='draft', title='Test', description='Test', last_verified_at=str(self.day),
                    source_url='https://www.gov.uk/test', free_publish_topic_date=str(self.day),
                    qa_native='PASS', qa_citation='PASS', qa_similarity='PASS', qa_compliance='PASS')
        return [(COLLECTION / lang / '2026-11-18-student-example-draft.md',
                 dict(meta, lang=lang or 'ja'), '') for lang in ('', 'en', 'ko', 'hi', 'zh-tw')]

    def test_boundary(self):
        for hour, day, count in [(19,15,0), (20,15,5), (0,16,0), (19,16,0), (20,16,0)]:
            slot = due_day(datetime(2026,12,day,hour,tzinfo=JST))
            result = choose(self.records(), slot, False)
            self.assertEqual(len(result), count)
            self.assertTrue(all(d == str(self.day) for _,d in result))

    def test_no_stale_language(self):
        data=self.records()
        data[0][1]["status"]="published"
        self.assertEqual(choose(data,date(2026,12,16),True),[])
        self.assertIsNone(due_day(datetime(2026,12,16,0,0,tzinfo=JST)))

    def test_retry(self):
        data = self.records()
        data[0][1]['status'] = 'published'
        data[1][1]['qa_native'] = 'FAIL'
        self.assertEqual(len(choose(data,self.day,False)),3)
        for _,meta,_ in data:
            meta['status']='published'
        self.assertEqual(choose(data,self.day,False),[])


if __name__ == '__main__':
    unittest.main()
