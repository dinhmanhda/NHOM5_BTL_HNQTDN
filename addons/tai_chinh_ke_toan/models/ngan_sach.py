from odoo import models, fields

class NganSach(models.Model):
    _name = 'ngan.sach'
    _description = 'Quản lý Ngân sách'

    name = fields.Char(string='Tên ngân sách', required=True)
    nam = fields.Integer(string='Năm', default=lambda self: fields.Date.today().year)
    tong_ngan_sach = fields.Float(string='Tổng ngân sách')
    da_su_dung = fields.Float(string='Đã sử dụng')
    con_lai = fields.Float(string='Còn lại', compute='_compute_con_lai')
    nhan_vien_quan_ly = fields.Many2one('nhan_vien', string='Nhân viên quản lý', ondelete='set null')

    def _compute_con_lai(self):
        for record in self:
            record.con_lai = record.tong_ngan_sach - record.da_su_dung