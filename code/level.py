#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
import sys
import pygame
import self
from pygame import Surface, Rect
from pygame.font import Font

from code.const import (
    C_WHITE, C_GREEN, C_CYAN,
    WIN_HEIGHT, MENU_OPTION, EVENT_ENEMY, SPAWN_TIME,
    EVENT_TIMEOUT, TIMEOUT_STEP, TIMEOUT_LEVEL
)
from code.enemy import Enemy
from code.entity import Entity
from code.entityFactory import EntityFactory
from code.entityMediator import EntityMediator
from code.player import Player


class Level:
    def __init__(self, window: Surface, name: str, game_mode: str, player_score: list[int]):
        self.timeout = TIMEOUT_LEVEL
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []

        # Background
        self.entity_list.extend(EntityFactory.get_entity(self.name + 'Bg'))

        # Players
        player1 = EntityFactory.get_entity('Player1')
        player1.score = player_score[0]
        self.entity_list.append(player1)

        if game_mode in [MENU_OPTION[1], MENU_OPTION[2]]:
            player2 = EntityFactory.get_entity('Player2')
            player2.score = player_score[1]
            self.entity_list.append(player2)

        pygame.time.set_timer(EVENT_ENEMY, SPAWN_TIME)
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)

    def run(self, player_score: list[int]):
        pygame.mixer_music.load(f'./assets/Level1BG.mp3')
        pygame.mixer_music.set_volume(0.3)
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()

        while True:
            clock.tick(60)
            pressed_keys = pygame.key.get_pressed()  # captura teclas
            for ent in self.entity_list:
                self.window.blit(ent.surf, ent.rect)
                ent.move()
                if isinstance(ent, Player):
                    shot = ent.shoot(pressed_keys)
                    if shot is not None:
                        self.entity_list.append(shot)
                elif isinstance(ent, Enemy):
                    shot = ent.shoot()  # se Enemy tiver shoot sem argumentos
                    if shot is not None:
                        self.entity_list.append(shot)

                # HUD
                if ent.name == 'Player1':
                    self.level_text(14, f'Player1 - Health: {ent.health} | Score: {ent.score}', C_GREEN, (10, 25))
                if ent.name == 'Player2':
                    self.level_text(14, f'Player2 - Health: {ent.health} | Score: {ent.score}', C_CYAN, (10, 45))

            # Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_ENEMY:
                    choice = random.choice(('Enemy1', 'Enemy2'))
                    self.entity_list.append(EntityFactory.get_entity(choice))
                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout <= 0:
                        for ent in self.entity_list:
                            if isinstance(ent, Player):
                                if ent.name == 'Player1':
                                    player_score[0] = ent.score
                                elif ent.name == 'Player2':
                                    player_score[1] = ent.score
                        return True

                found_player = False
                for ent in self.entity_list:
                    if isinstance(ent, Player):
                        found_player = True

                if not found_player:
                    return False

            # Verifica se ainda há jogadores vivos
            if not any(isinstance(ent, Player) for ent in self.entity_list):
                return False
            players_to_remove = []

            for ent in self.entity_list:
                if isinstance(ent, Player):
                    for other in self.entity_list:
                        if isinstance(other, Enemy) and ent.rect.colliderect(other.rect):
                            print(f"{ent.name} colidiu com {other.name}! MORREU")
                            players_to_remove.append(ent)

            # Remove os players mortos da lista de entidades
            for dead_player in players_to_remove:
                self.entity_list.remove(dead_player)

            # Se todos os players morreram, encerra o nível
            if not any(isinstance(ent, Player) for ent in self.entity_list):
                print("GAME OVER - Todos os players morreram")
                return False

            # HUD geral
            self.level_text(14, f'{self.name} - Timeout: {self.timeout / 1000:.1f}s', C_WHITE, (10, 5))
            self.level_text(14, f'fps: {clock.get_fps():.0f}', C_WHITE, (10, WIN_HEIGHT - 35))
            self.level_text(14, f'entidades: {len(self.entity_list)}', C_WHITE, (10, WIN_HEIGHT - 20))
            pygame.display.flip()



    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        font: Font = pygame.font.SysFont("Lucida Sans Typewriter", text_size)
        surf: Surface = font.render(text, True, text_color).convert_alpha()
        rect: Rect = surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(surf, rect)

        EntityMediator.verifica_colisao(entity_list=self.entity_list)
        EntityMediator.verifica_vida(entity_list=self.entity_list)