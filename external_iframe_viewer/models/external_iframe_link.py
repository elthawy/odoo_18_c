from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import re


class ExternalIframeLink(models.Model):
    _name = 'external.iframe.link'
    _description = 'رابط خارجي لعرضه في iframe'
    _order = 'id desc'

    name = fields.Char(string='اسم الرابط', required=True)
    url = fields.Char(string='رابط URL', required=True)
    active = fields.Boolean(string='مفعل', default=True)
    safe_url = fields.Char(string='رابط آمن', compute='_compute_safe_url', store=True)
    iframe_html = fields.Html(string='iFrame HTML', compute='_compute_iframe_html', sanitize=False)

    state = fields.Selection([
        ('create', 'Create')
    ])

    def action_create(self):
        self.state = 'create'

    @api.depends('url')
    def _compute_safe_url(self):
        for record in self:
            record.safe_url = False

            if not record.url:
                continue

            # التحقق من أن الرابط يبدأ بـ http أو https
            if not record.url.startswith(('http://', 'https://')):
                continue

            # تحويل رابط يوتيوب إلى رابط تضمين
            youtube_match = re.match(r'(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&]+)',
                                     record.url)
            if youtube_match:
                video_id = youtube_match.group(1)
                record.safe_url = f'https://www.youtube.com/embed/{video_id}'
            else:
                # للروابط العادية، نستخدم الرابط مباشرة
                record.safe_url = record.url

    @api.depends('safe_url')
    def _compute_iframe_html(self):
        for record in self:
            if record.safe_url:
                record.iframe_html = f'''
                    <div class="video-container">
                        <iframe 
                            src="{record.safe_url}" 
                            style="width:250%; height:80%; border:1px solid #ddd; background:#fff;"
                            frameborder="0"
                            allowfullscreen="true"
                        ></iframe>
                    </div>
                '''
            else:
                record.iframe_html = '''
                    <div class="video-container">
                        <div class="no-link-message">
                            <div class="alert alert-info">
                                <i class="fa fa-info-circle" style="font-size:24px; margin-bottom:10px;"></i>
                                <p style="margin:0;">أدخل رابط صالح في الحقل أعلاه ثم احفظ السجل لرؤية المعاينة</p>
                            </div>
                        </div>
                    </div>
                '''

    @api.constrains('url')
    def _check_url(self):
        for record in self:
            if not record.url:
                continue

            if not record.url.startswith(('http://', 'https://')):
                raise ValidationError(_('الرابط يجب أن يبدأ بـ http:// أو https://'))

            if any(char in record.url for char in ['"', "'", '<', '>', 'javascript:']):
                raise ValidationError(_('الرابط يحتوي على أحرف غير مسموحة'))




class ExternalIframeLink(models.Model):
    _inherit = 'external.iframe.link'

    def action_open_fullscreen(self):
        """فتح الرابط في نافذة جديدة كامل الشاشة"""
        self.ensure_one()
        if self.safe_url:
            return {
                'type': 'ir.actions.act_url',
                'url': self.safe_url,
                'target': 'new',
            }
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'رابط غير صالح',
                'message': 'الرجاء إدخال رابط صالح أولاً',
                'sticky': False,
            }
        }






