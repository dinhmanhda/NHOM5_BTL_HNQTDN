from odoo import models, fields

class ThanhToan(models.Model):
    _name = 'thanh.toan'
    _description = 'Quản lý Thanh toán'

    name = fields.Char(string='Mã thanh toán', required=True)
    hoa_don_id = fields.Many2one('hoa.don', string='Hóa đơn liên quan')
    so_tien_thanh_toan = fields.Float(string='Số tiền thanh toán')
    ngay_thanh_toan = fields.Date(string='Ngày thanh toán', default=fields.Date.context_today)
    phuong_thuc = fields.Selection([
        ('tien_mat', 'Tiền mặt'),
        ('chuyen_khoan', 'Chuyển khoản'),
        ('the_tin_dung', 'Thẻ tín dụng')
    ], string='Phương thức thanh toán')
    nhan_vien_thanh_toan = fields.Many2one('nhan_vien', string='Nhân viên thanh toán', ondelete='set null')