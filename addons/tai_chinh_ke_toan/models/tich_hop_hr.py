from odoo import models, fields, api

class TichHopHR(models.Model):
    _name = 'tich.hop.hr'
    _description = 'Tích hợp với Nhân sự'

    name = fields.Char(string='Tiêu đề', default='Thông tin HR', required=True)
    nhan_vien_id = fields.Many2one(
        'nhan_vien', string='Nhân viên QLNS', required=True,
        ondelete='cascade', help='Xóa bản ghi tich.hop.hr khi nhân viên QLNS bị xóa')
    thong_tin_tai_chinh = fields.Text(string='Thông tin tài chính')
    lich_su_thanh_toan = fields.One2many('thanh.toan', 'nhan_vien_thanh_toan', string='Lịch sử thanh toán')
    tai_san_phu_trach = fields.Many2many('tai.san', string='Tài sản phụ trách')

    def sync_hr_employees(self):
        """Tự động tạo danh sách tích hợp HR từ module quản lý nhân sự (QLNS) nếu có.

        Xóa bản ghi không thuộc về nhân viên hợp lệ (orphan) và tạo bản ghi mới
        cho những nhân viên hiện có mà chưa tích hợp.
        """
        qlns_employees = self.env['nhan_vien'].search([])

        # Xóa các record tich.hop.hr chỉ tham chiếu đến nhân viên đã bị xóa
        if qlns_employees:
            orphans = self.search([('nhan_vien_id', '!=', False), ('nhan_vien_id', 'not in', qlns_employees.ids)])
            if orphans:
                orphans.unlink()

        existing_q_ids = self.search([('nhan_vien_id', 'in', qlns_employees.ids)]).mapped('nhan_vien_id').ids
        new_records = []

        for nv in qlns_employees.filtered(lambda r: r.id not in existing_q_ids):
            new_records.append({
                'nhan_vien_id': nv.id,
                'name': f'Tích hợp {nv.ho_ten}',
            })
        if new_records:
            self.create(new_records)

        return True

    def action_sync_hr(self):
        return self.sync_hr_employees()