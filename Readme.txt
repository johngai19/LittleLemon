Back-end Developer Capstone Project - Little Lemon Web Application

Django project: littlelemon (apps: restaurant, LittleLemonAPI)
Backend connected to a MySQL database named LittleLemon.
User registration and authentication are implemented with Djoser and
DRF token authentication. Unit tests are in LittleLemonAPI/tests/
(run: python manage.py test). The APIs below were tested with an
HTTP client (Insomnia-equivalent requests).

API paths for peer testing:

Static home page (no authentication):
  /restaurant/                        Little Lemon home page (static HTML + logo)

Menu API - restaurant app (no authentication):
  /restaurant/menu/                   GET list of menu items, POST a new item
  /restaurant/menu/<int:pk>          GET / PUT / DELETE a single menu item

Table booking API - restaurant app (Bearer token REQUIRED):
  /restaurant/booking/tables          GET list of bookings, POST a new booking
  /restaurant/booking/tables/<int:pk> GET / PUT / DELETE a single booking

Menu items API - LittleLemonAPI app (no authentication):
  /api/menu-items/                    GET list of menu items, POST a new item
  /api/menu-items/<int:pk>            GET / PUT / DELETE a single menu item
  /api/message/                       Protected test view (Bearer token required)

Registration and authentication (Djoser):
  /auth/users/                        POST to register a new user
  /auth/token/login/                  POST username + password to get a token
  /auth/token/logout/                 POST with token to log out
  /api-token-auth/                    POST username + password to get a token

Send the token in the Authorization header as: Token <token>
(the secured booking API also accepts the Bearer scheme used in the course).
