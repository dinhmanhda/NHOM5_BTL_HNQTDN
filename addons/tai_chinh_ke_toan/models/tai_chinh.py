from odoo import models, fields

class TaiChinh(models.Model):
    _name = 'tai.chinh'
    _description = 'Quản lý Thu Chi'

    name = fields.Char(string='Nội dung giao dịch', required=True)
    ngay_gd = fields.Date(string='Ngày thực hiện', default=fields.Date.context_today)
    so_tien = fields.Float(string='Số tiền (VNĐ)')
    loai_gd = fields.Selection([
        ('thu', 'Thu tiền'),
        ('chi', 'Chi tiền')
    ], string='Phân loại', default='thu')
    state = fields.Selection([
        ('draft', 'Dự thảo'),
        ('done', 'Hoàn tất')
    ], string='Trạng thái', default='draft')
    nhan_vien_thuc_hien = fields.Many2one('nhan_vien', string='Nhân viên thực hiện', ondelete='set null')

    def action_confirm(self):
        for record in self:
            record.state = 'done'