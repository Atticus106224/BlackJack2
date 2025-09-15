"""
Filename: main.py
Author: <Mayland, Atticus>
Created: <08/26/2025>
Instructor: Holtslander
"""

import pygame
import json
from Blackjack import Blackjack
from card import Card
from Blackjack import Player
from Blackjack import button

SCREEN_HEIGHT = 1000
SCREEN_WIDTH = 1200


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Blackjack")
    clock = pygame.time.Clock()

    # Loady loady
    try:
        start_img = pygame.image.load("start.png").convert_alpha()
        logo = pygame.image.load("logo.png").convert_alpha()
        hit_img = pygame.image.load("hit.png").convert_alpha()
        stand_img = pygame.image.load("stand.png").convert_alpha()
    except pygame.error as e:
        print(f"Failed to load an image: {e}")
        return

    start_button = button(200, 600, start_img, 1)

    # Load cards from JSON
    cards = []
    try:
        with open("./card_setup.json", 'r') as c:
            json_card_list = json.load(c)
            for entry in json_card_list:
                cards.append(Card(entry["name"], entry["path"], entry["value"], entry["suit"]))
    except Exception as e:
        print(f"Error loading cards: {e}")
        return

    game_started = False

 # important buttons
    hit_button = button(50, 800, hit_img, 1.5)
    stand_button = button(700, 789, stand_img, 1.6)

    running = True
    while running:
        clock.tick(60)
        screen.fill((1, 65, 32))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not game_started:
            screen.blit(logo, (300, 100))
            if start_button.draw(screen):
                game_started = True
        else:
            # buttons
            if hit_button.draw(screen):
                print("Hit pressed")
                #ima kill myself making this

            if stand_button.draw(screen):
                print("Stand pressed")
                # Add logic

        pygame.display.update()

    pygame.quit()



if __name__ == "__main__":
    main()

