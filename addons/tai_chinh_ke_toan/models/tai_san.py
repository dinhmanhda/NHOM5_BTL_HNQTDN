from odoo import models, fields

class TaiSan(models.Model):
    _name = 'tai.san'
    _description = 'Quản lý Tài sản'

    name = fields.Char(string='Tên tài sản', required=True)
    ma_tai_san = fields.Char(string='Mã định danh')
    gia_tri = fields.Float(string='Giá trị tài sản')
    ngay_mua = fields.Date(string='Ngày mua')
    tinh_trang = fields.Selection([
        ('tot', 'Hoạt động tốt'),
        ('hong', 'Đang bảo trì/Hỏng'),
        ('thanh_ly', 'Đã thanh lý')
    ], string='Tình trạng', default='tot')
    nhan_vien_phu_trach = fields.Many2one('nhan_vien', string='Nhân viên phụ trách', ondelete='set null')