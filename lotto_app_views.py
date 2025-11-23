from django.shortcuts import render, redirect
from django.contrib import messages
from .models import LottoDraw, LottoTicket
import random

def index(request):
    """메인 페이지"""
    # 최신 회차 가져오기
    latest_draw = LottoDraw.objects.first()
    
    # 내 티켓 목록
    my_tickets = []
    if latest_draw:
        my_tickets = LottoTicket.objects.filter(draw=latest_draw)
    
    context = {
        'latest_draw': latest_draw,
        'my_tickets': my_tickets,
    }
    return render(request, 'lotto_app/index.html', context)


def buy_auto_lotto(request):
    """자동 로또 구매"""
    # 최신 회차 가져오기 또는 새로 생성
    latest_draw = LottoDraw.objects.first()
    
    if not latest_draw:
        # 첫 회차 생성
        round_number = 1
        latest_draw = LottoDraw.objects.create(round_number=round_number)
    else:
        # 이미 추첨된 회차면 새 회차 생성
        if latest_draw.is_drawn:
            round_number = latest_draw.round_number + 1
            latest_draw = LottoDraw.objects.create(round_number=round_number)
    
    # 자동 번호 생성 (1-45 중 6개)
    numbers = sorted(random.sample(range(1, 46), 6))
    numbers_str = ','.join(map(str, numbers))
    
    # 티켓 생성
    LottoTicket.objects.create(
        draw=latest_draw,
        numbers=numbers_str,
        is_auto=True
    )
    
    messages.success(request, f'로또 구매 완료! 번호: {numbers_str}')
    return redirect('index')


def draw_lotto(request):
    """로또 추첨 (관리자용)"""
    latest_draw = LottoDraw.objects.first()
    
    if not latest_draw:
        messages.error(request, '추첨할 회차가 없습니다.')
        return redirect('index')
    
    if latest_draw.is_drawn:
        messages.warning(request, '이미 추첨이 완료된 회차입니다.')
        return redirect('index')
    
    # 당첨 번호 추첨
    latest_draw.draw_winning_numbers()
    
    # 모든 티켓의 당첨 여부 확인
    tickets = LottoTicket.objects.filter(draw=latest_draw)
    for ticket in tickets:
        ticket.check_winning()
    
    messages.success(request, f'{latest_draw.round_number}회차 추첨 완료!')
    return redirect('index')


def check_results(request):
    """당첨 결과 확인"""
    latest_draw = LottoDraw.objects.first()
    
    if not latest_draw or not latest_draw.is_drawn:
        messages.warning(request, '아직 추첨이 진행되지 않았습니다.')
        return redirect('index')
    
    my_tickets = LottoTicket.objects.filter(draw=latest_draw)
    
    context = {
        'latest_draw': latest_draw,
        'my_tickets': my_tickets,
    }
    return render(request, 'lotto_app/results.html', context)