from django.contrib import admin
from .models import Enrollment, Progress, Review, Wishlist, Certificate

admin.site.register(Enrollment)
admin.site.register(Progress)
admin.site.register(Review)
admin.site.register(Wishlist)
admin.site.register(Certificate)