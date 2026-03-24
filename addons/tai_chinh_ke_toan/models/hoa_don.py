from odoo import models, fields

class HoaDon(models.Model):
    _name = 'hoa.don'
    _description = 'Quản lý Hóa đơn'

    name = fields.Char(string='Số hóa đơn', required=True)
    ngay_hoa_don = fields.Date(string='Ngày hóa đơn', default=fields.Date.context_today)
    khach_hang = fields.Char(string='Khách hàng')
    tong_tien = fields.Float(string='Tổng tiền')
    trang_thai = fields.Selection([
        ('draft', 'Dự thảo'),
        ('confirmed', 'Đã xác nhận'),
        ('paid', 'Đã thanh toán')
    ], string='Trạng thái', default='draft')
    nhan_vien_phu_trach = fields.Many2one('nhan_vien', string='Nhân viên phụ trách (QLNS)', ondelete='set null')