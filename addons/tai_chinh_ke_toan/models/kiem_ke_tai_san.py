from odoo import models, fields

class KiemKeTaiSan(models.Model):
    _name = 'kiem.ke.tai.san'
    _description = 'Kiểm kê Tài sản'

    name = fields.Char(string='Mã kiểm kê', required=True)
    ngay_kiem_ke = fields.Date(string='Ngày kiểm kê', default=fields.Date.context_today)
    tai_san_ids = fields.Many2many('tai.san', string='Danh sách tài sản')
    nhan_vien_kiem_ke = fields.Many2one('nhan_vien', string='Nhân viên kiểm kê', ondelete='set null')
    ghi_chu = fields.Text(string='Ghi chú')