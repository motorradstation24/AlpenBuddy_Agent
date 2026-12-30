import runpy
import unittest
from pathlib import Path

from reportlab.pdfgen.canvas import Canvas


renderer = runpy.run_path(str(Path(__file__).resolve().parents[1] / '.agents' /
                              'skills' / 'alpine-report' / 'scripts' / 'render.py'))


def example():
    return dict(area='Test', target='01.01.2026', activity_name='Skitour',
                question='Übungsfrage', as_of='01.01.2026 MEZ', summary='Kurzantwort',
                factors=['Lage'], map_note='Keine Kartenrechte im Test',
                weather=[{'text': 'Wetter'}], synoptic_note='Keine Bodenanalyse im Test',
                history=[{'text': 'Verlauf'}], activity=[{'text': 'Wirkung'}],
                hazards=[{'text': 'Gefahren'}], conclusion=[{'text': 'Abwägung'}],
                sources=[{'text': 'Test', 'url': 'https://example.org/'}])


class ReportTest(unittest.TestCase):
    def test_source_list_that_fits_one_page_is_not_split(self):
        data = example()
        data['sources'] *= 23
        pages, _ = renderer['layout'](data)
        self.assertEqual(sum('url' in b for b in pages[-1]['blocks']), 23)

    def test_flow_keeps_heading_and_content_together(self):
        data = example()
        data['activity'] = [{'heading': 'Passage'}, {'text': 'Beschreibung ' * 65}] * 16
        pages, _ = renderer['layout'](data)
        self.assertGreater(len(pages), 4)
        for page in pages:
            self.assertNotIn('heading', page['blocks'][-1])
        self.assertEqual(sum(b.get('heading') == 'Passage' for p in pages
                             for b in p['blocks']), 16)
        self.assertTrue(renderer['create'](data).startswith(b'%PDF'))

    def test_station_color_and_common_range_across_data_types(self):
        data = example()
        for kind, name, value in [('Messung', 'Tal', -8), ('Modellhistorie', 'Talmodell', 2),
                                  ('Prognose', 'Talmodell', 11)]:
            data['history'].append(dict(title='Temperatur', unit='°C', context='MEZ',
                scale_group='T', caption='Test', series=[dict(name=name, station_id='tal',
                kind=kind, step_min=60, data=[['2026-01-01T08:00+01:00', value],
                ['2026-01-01T09:00+01:00', None], ['2026-01-01T10:00+01:00', value]])]))
        _, (colors, groups) = renderer['layout'](data)
        self.assertEqual(len(colors), 1)
        self.assertEqual((min(groups['T'][1]), max(groups['T'][1])), (-8, 11))
        data['history'][-1]['unit'] = 'cm'
        with self.assertRaisesRegex(ValueError, 'Einheiten'):
            renderer['create'](data)

    def test_map_accepts_zero_but_rejects_invalid_snow_and_hidden_points(self):
        station = dict(name='Tal', height_m=1000, hs_cm=0, time='08:00',
                       point=[120, 80], box=[10, 10])
        start = dict(role='start', name='Start', value='Ort', point=[220, 80], box=[260, 10])
        block = dict(stations=[station, start], scale_px=40, scale_label='1 km')
        def draw():
            renderer['station_labels'](Canvas(None), block, 0, 200, 500, 200, 1)
        draw()
        station['hs_cm'] = -1
        with self.assertRaisesRegex(ValueError, 'Schneehöhe'):
            draw()
        station['hs_cm'] = 5
        start['point'] = [122, 80]
        with self.assertRaisesRegex(ValueError, 'Kartenpunkte'):
            draw()
        start['point'] = [109, 58]
        with self.assertRaisesRegex(ValueError, 'Verbindungslinie'):
            draw()
