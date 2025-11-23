from django.contrib import admin
from .models import LottoDraw, LottoTicket

@admin.register(LottoDraw)
class LottoDrawAdmin(admin.ModelAdmin):
    list_display = ['round_number', 'draw_date', 'winning_numbers', 'bonus_number', 'is_drawn']
    list_filter = ['is_drawn', 'draw_date']
    search_fields = ['round_number']
    readonly_fields = ['draw_date']

@admin.register(LottoTicket)
class LottoTicketAdmin(admin.ModelAdmin):
    list_display = ['draw', 'numbers', 'purchase_date', 'is_auto', 'prize_rank']
    list_filter = ['is_auto', 'prize_rank', 'purchase_date']
    search_fields = ['numbers']
    readonly_fields = ['purchase_date']