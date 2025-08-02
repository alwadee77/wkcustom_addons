# from odoo import http
# from odoo.http import request
# from odoo.addons.odoo_marketplace.controllers.main import AuthSignupHome
#
#
# class SellerSignupExtend(AuthSignupHome):
#
#     @http.route('/seller/signup', type='http', auth="public", website=True, csrf=True)
#     def seller_signup_form(self, *args, **kw):
#         qcontext = self.get_auth_signup_qcontext()
#
#         if not request.website.enable_marketplace:
#             print("🔍 kw keys:", kw.keys())
#             return request.render('http_routing.404')
#         print("🔍 kw keys:", kw.keys())
#         print("🔍 request method:", request.httprequest.method)
#
#         if kw.get("name") and request.httprequest.method == 'POST':
#             try:
#                 # uploaded_file = request.httprequest.files.get('x_vat_document')
#                 uploaded_file = request.httprequest.files.get('x_vat_document')
#                 if not uploaded_file:
#                     print("❌ No file uploaded.")
#                 else:
#                     print("✅ Uploaded file name:", uploaded_file.filename)
#                 # Update qcontext with extra fields for signup processing
#                 qcontext.update({
#                     'x_vat_number': kw.get('x_vat_number'),
#                     'x_registration_number': kw.get('x_registration_number'),
#                     'x_license_number': kw.get('x_license_number'),
#                     'x_unity_number': kw.get('x_unity_number'),
#                     'x_vat_document': kw.get('x_vat_document'),
#                     'is_book_donor': kw.get('is_book_donor'),
#                 })
#
#                 self.do_signup(qcontext)
#
#                 user = request.env['res.users'].sudo().search([
#                     ('login', '=', qcontext.get('login'))
#                 ], limit=1)
#
#                 if user:
#                     user.partner_id.sudo().write({
#                         'x_vat_number': qcontext.get('x_vat_number'),
#                         'x_registration_number': qcontext.get('x_registration_number'),
#                         'x_license_number': qcontext.get('x_license_number'),
#                         'x_unity_number': qcontext.get('x_unity_number'),
#                         'x_vat_document': qcontext.get('x_vat_document'),
#                         'is_book_donor': qcontext.get('is_book_donor'),
#                     })
#
#                 self.web_login(*args, **kw)
#                 return website_marketplace_dashboard().account()
#
#             except Exception as e:
#                 qcontext['error'] = str(e)
#
#         if kw.get("signup_from_seller_page") == "true":
#             qcontext.pop("error", None)
#             qcontext.update({"set_seller": True, "hide_top_menu": True})
#
#         return request.render('odoo_marketplace.mp_seller_signup', qcontext)
#
import base64
from odoo import http
from odoo.http import request
from odoo.addons.odoo_marketplace.controllers.main import AuthSignupHome
from odoo.addons.odoo_marketplace.controllers.main import website_marketplace_dashboard


class SellerSignupExtend(AuthSignupHome):

    def _signup_with_values(self, token, values):
        """Extend signup values with custom fields."""
        params = dict(request.params)

        # Add your custom fields to values
        values.update({
            'x_vat_number': params.get('x_vat_number'),
            'x_registration_number': params.get('x_registration_number'),
            'x_license_number': params.get('x_license_number'),
            'x_unity_number': params.get('x_unity_number'),
            # File fields will be handled separately
        })

        return super(SellerSignupExtend, self)._signup_with_values(token, values)

    # @http.route('/seller/signup', type='http', auth="public", website=True, csrf=True)
    @http.route('/seller/signup', type='http', auth="public", website=True, methods=['GET', 'POST'], csrf=True)
    def seller_signup_form2(self, *args, **kw):
        qcontext = self.get_auth_signup_qcontext()
        print("📥 POST data received:", kw)
        if not request.website.enable_marketplace:
            return request.render('http_routing.404')

        if request.httprequest.method == 'POST' and kw.get('name'):
            try:
                # Save binary file from POSTed file
                uploaded_file = request.httprequest.files.get('x_vat_document')
                if uploaded_file:
                    print("✅ File name:", uploaded_file.filename)
                    print("✅ File size:", len(uploaded_file.read()))
                    uploaded_file.seek(0)  # Don't forget to reset after reading
                binary_content = False
                filename = False
                if uploaded_file:
                    binary_content = base64.b64encode(uploaded_file.read())
                    filename = uploaded_file.filename

                # Proceed with signup (this calls _signup_with_values)
                self.do_signup(qcontext)

                # Find the created user
                user = request.env['res.users'].sudo().search([
                    ('login', '=', qcontext.get('login'))
                ], limit=1)

                if user:
                    user.partner_id.sudo().write({
                        'x_vat_document': binary_content,
                        'x_vat_document_filename': filename,  # optional field to store filename
                        'is_book_donor': filename  # if you're using this field
                    })

                self.web_login(*args, **kw)
                return website_marketplace_dashboard().account()

            except Exception as e:
                qcontext['error'] = str(e)

        if kw.get("signup_from_seller_page") == "true":
            qcontext.pop("error", None)
            qcontext.update({"set_seller": True, "hide_top_menu": True})

        return request.render('odoo_marketplace.mp_seller_signup', qcontext)
