from django.db import models
import random

class LottoDraw(models.Model):
    """로또 회차 정보"""
    round_number = models.IntegerField(unique=True, verbose_name="회차")
    draw_date = models.DateTimeField(auto_now_add=True, verbose_name="추첨일")
    winning_numbers = models.CharField(max_length=100, blank=True, verbose_name="당첨 번호")
    bonus_number = models.IntegerField(null=True, blank=True, verbose_name="보너스 번호")
    is_drawn = models.BooleanField(default=False, verbose_name="추첨 완료 여부")

    class Meta:
        ordering = ['-round_number']
        verbose_name = "로또 회차"
        verbose_name_plural = "로또 회차 목록"

    def __str__(self):
        return f"{self.round_number}회차"

    def draw_winning_numbers(self):
        """당첨 번호 추첨"""
        if not self.is_drawn:
            numbers = random.sample(range(1, 46), 7)
            self.winning_numbers = ','.join(map(str, sorted(numbers[:6])))
            self.bonus_number = numbers[6]
            self.is_drawn = True
            self.save()
            return True
        return False

    def get_winning_numbers_list(self):
        """당첨 번호를 리스트로 반환"""
        if self.winning_numbers:
            return list(map(int, self.winning_numbers.split(',')))
        return []


class LottoTicket(models.Model):
    """로또 티켓 정보"""
    draw = models.ForeignKey(LottoDraw, on_delete=models.CASCADE, verbose_name="회차")
    numbers = models.CharField(max_length=100, verbose_name="선택 번호")
    purchase_date = models.DateTimeField(auto_now_add=True, verbose_name="구매일")
    is_auto = models.BooleanField(default=True, verbose_name="자동 선택 여부")
    prize_rank = models.IntegerField(null=True, blank=True, verbose_name="당첨 등수")

    class Meta:
        ordering = ['-purchase_date']
        verbose_name = "로또 티켓"
        verbose_name_plural = "로또 티켓 목록"

    def __str__(self):
        return f"{self.draw.round_number}회차 - {self.numbers}"

    def get_numbers_list(self):
        """선택 번호를 리스트로 반환"""
        return list(map(int, self.numbers.split(',')))

    def check_winning(self):
        """당첨 확인 및 등수 계산"""
        if not self.draw.is_drawn:
            return None

        my_numbers = set(self.get_numbers_list())
        winning_numbers = set(self.draw.get_winning_numbers_list())
        bonus_number = self.draw.bonus_number

        match_count = len(my_numbers & winning_numbers)
        has_bonus = bonus_number in my_numbers

        if match_count == 6:
            self.prize_rank = 1
        elif match_count == 5 and has_bonus:
            self.prize_rank = 2
        elif match_count == 5:
            self.prize_rank = 3
        elif match_count == 4:
            self.prize_rank = 4
        elif match_count == 3:
            self.prize_rank = 5
        else:
            self.prize_rank = None

        self.save()
        return self.prize_rank
