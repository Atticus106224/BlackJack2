"""
Filename: blackjack.py
Author: <Mayland, Atticus>
Created: <08/26/2025>
Instructor: Holtslander
"""

import pygame
import json
import random

class button:
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw(self, screen):
        action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        screen.blit(self.image, (self.rect.x, self.rect.y))

        return action


class Blackjack:
    def __init__(self, deck):
        self.perm_deck = deck[:]
        self.deck = deck[:]
        random.shuffle(self.deck)

    def deal(self):
        if len(self.deck) == 0:
            self.reset()
            random.shuffle(self.deck)
        return self.deck.pop()

    def reset(self):
        self.deck = self.perm_deck[:]

class Player:
    def __init__(self, money):
        self.cards = []
        self.money = money
        self.hand_value = 0

    def add_card(self, card):
        self.cards.append(card)

    def calc_hand(self):
        total = 0
        aces = 0
        for card in self.cards:
            total += card.value
            if 'ace' in card.name:
                aces += 1
        while total > 21 and aces:
            total -= 10
            aces -= 1
        self.hand_value = total

    def get_value(self):
        return self.hand_value

    def reset_cards(self):
        self.cards = []
        self.hand_value = 0

def draw_cards(screen, cards, start_x, start_y):
    x = start_x
    for card in cards:
        card.move(x, start_y)
        card.update(screen)
        x += 100

def hit(blackjack_game, player, screen):
    card = blackjack_game.deal()
    player.add_card(card)
    player.calc_hand()
    print(f"Player drew {card.name}, hand value: {player.get_value()}")

    if player.get_value() > 21:
        print("Player busted!")





