from django.contrib import admin

from busapp.models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(DriverTable)
admin.site.register(OwnerTable)
admin.site.register(BusTable)
admin.site.register(BusstopTable)
admin.site.register(BusrouteTable)
admin.site.register(FeedbackTable)
admin.site.register(ComplaintTable)


