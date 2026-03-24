from odoo import models, fields

class BaoCaoTaiChinh(models.Model):
    _name = 'bao.cao.tai.chinh'
    _description = 'Báo cáo Tài chính'

    name = fields.Char(string='Tên báo cáo', required=True)
    loai_bao_cao = fields.Selection([
        ('tong_hop', 'Tổng hợp'),
        ('chi_tiet', 'Chi tiết')
    ], string='Loại báo cáo')
    ngay_bao_cao = fields.Date(string='Ngày báo cáo', default=fields.Date.context_today)
    noi_dung = fields.Text(string='Nội dung báo cáo')
    nhan_vien_tao = fields.Many2one('nhan_vien', string='Nhân viên tạo', ondelete='set null')
