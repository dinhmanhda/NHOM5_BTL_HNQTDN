from odoo import models, fields

class BaoCaoThue(models.Model):
    _name = 'bao.cao.thue'
    _description = 'Báo cáo Thuế'

    name = fields.Char(string='Tên báo cáo thuế', required=True)
    ky_bao_cao = fields.Selection([
        ('thang', 'Tháng'),
        ('quy', 'Quý'),
        ('nam', 'Năm')
    ], string='Kỳ báo cáo')
    nam = fields.Integer(string='Năm', default=lambda self: fields.Date.today().year)
    tong_thue = fields.Float(string='Tổng thuế')
    nhan_vien_bao_cao = fields.Many2one('nhan_vien', string='Nhân viên báo cáo', ondelete='set null')
