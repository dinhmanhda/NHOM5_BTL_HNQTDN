from odoo import models, fields

class LienKetLuong(models.Model):
    _name = 'lien.ket.luong'
    _description = 'Liên kết Lương Nhân sự'

    nhan_vien = fields.Many2one('nhan_vien', string='Nhân viên', required=True, ondelete='cascade')
    luong_co_ban = fields.Float(string='Lương cơ bản')
    phu_cap = fields.Float(string='Phụ cấp')
    thue_tncn = fields.Float(string='Thuế TNCN')
    tong_luong = fields.Float(string='Tổng lương', compute='_compute_tong_luong')

    def _compute_tong_luong(self):
        for record in self:
            record.tong_luong = record.luong_co_ban + record.phu_cap - record.thue_tncn