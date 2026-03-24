from odoo import models, fields

class QuanLyThue(models.Model):
    _name = 'quan.ly.thue'
    _description = 'Quản lý Thuế'

    name = fields.Char(string='Mã thuế', required=True)
    loai_thue = fields.Selection([
        ('vat', 'VAT'),
        ('thue_tncn', 'Thuế TNCN'),
        ('thue_doanh_nghiep', 'Thuế Doanh nghiệp')
    ], string='Loại thuế')
    ti_le_thue = fields.Float(string='Tỷ lệ thuế (%)')
    so_tien_thue = fields.Float(string='Số tiền thuế')
    nhan_vien_ap_dung = fields.Many2one('nhan_vien', string='Nhân viên áp dụng', ondelete='set null')