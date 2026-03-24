from odoo import models, fields, api


class BaoCaoHoatDongKinhDoanh(models.Model):
    _name = 'bao.cao.hd.kinh.doanh'
    _description = 'Báo cáo Kết quả hoạt động kinh doanh'

    name = fields.Char(string='Tên báo cáo', required=True)
    nam = fields.Char(string='Năm', required=True)
    thang = fields.Selection([(str(i), str(i)) for i in range(1, 13)], string='Tháng')
    doanh_thu = fields.Float(string='Doanh thu', digits=(16, 2), default=0.0)
    chi_phi = fields.Float(string='Chi phí', digits=(16, 2), default=0.0)
    loi_nhuan = fields.Float(string='Lợi nhuận', compute='_compute_loi_nhuan', store=True)
    ghi_chu = fields.Text(string='Ghi chú')

    @api.depends('doanh_thu', 'chi_phi')
    def _compute_loi_nhuan(self):
        for rec in self:
            rec.loi_nhuan = rec.doanh_thu - rec.chi_phi
