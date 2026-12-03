import unittest
from validasi_screener import validasi


class Kontrak(unittest.TestCase):
    def feed(self, kandidat):
        return dict(versi=2, top=[], status_valid=True, alasan=None, preset=[
            dict(id='a', jenis='induk', aktif=True, riset=False, kandidat=[kandidat])])

    def kandidat(self, **kwargs):
        return dict(dict(label='SIAP', prioritas=False, siap_ai=True, skor=80,
                         sl=90, close=110, entry=100, tp=120), **kwargs)

    def test_target_valid(self):
        self.assertTrue(validasi(self.feed(self.kandidat())))

    def test_tanpa_target(self):
        self.assertTrue(validasi(self.feed(self.kandidat(
            jenis_exit='tanpa_tp', tp=None, harga_acuan=120))))

    def test_acuan_bukan_target_tetap_batas_entry(self):
        with self.assertRaises(ValueError):
            validasi(self.feed(self.kandidat(jenis_exit='tanpa_tp', tp=None, harga_acuan=95)))

    def test_entry_invalid(self):
        with self.assertRaises(ValueError):
            validasi(self.feed(self.kandidat(entry=130)))
        with self.assertRaises(ValueError):
            validasi(self.feed(self.kandidat(entry=80)))

    def test_target_wajib_untuk_exit_target(self):
        with self.assertRaises(ValueError):
            validasi(self.feed(self.kandidat(tp=None, harga_acuan=120)))


if __name__ == '__main__':
    unittest.main()
