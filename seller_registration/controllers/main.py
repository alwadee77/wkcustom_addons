from odoo import http
from odoo.http import request

class SellerSignup(http.Controller):

    # ✅ SHOW the form
    @http.route(['/seller/signup'], type='http', auth='public', website=True)
    def seller_signup_page(self, **kwargs):
        return request.render("seller_registration.seller_signup_page")

    # ✅ HANDLE form submission
    @http.route(['/seller/signup/submit'], type='http', auth='public', website=True, csrf=False)
    def seller_signup_form(self, **post):
        name = post.get('name')
        email = post.get('email')
        phone = post.get('phone')

        if name and email:
            request.env['sellers.seller'].sudo().create({
                'name': name,
                'email': email,
                'phone': phone,
                # 'is_seller': True,
                # 'customer_rank': 0,
                # 'supplier_rank': 1,
            })
        return request.redirect('/thank-you')

    @http.route(['/thank-you'], type='http', auth='public', website=True)
    def thank_you_page(self, **kwargs):
        return "<h3>شكراً لتسجيلك، سنراجع معلوماتك ونتواصل معك قريباً.</h3>"
