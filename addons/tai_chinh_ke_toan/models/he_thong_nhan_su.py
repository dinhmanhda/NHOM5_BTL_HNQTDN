from odoo import models, fields

class HrEmployeeExtend(models.Model):
    _inherit = 'hr.employee'
    
    lien_ket_luong_ids = fields.One2many('lien.ket.luong', 'nhan_vien', string='Liên kết Lương')
    tich_hop_hr_ids = fields.One2many('tich.hop.hr', 'nhan_vien_id', string='Thông tin Tài chính')
