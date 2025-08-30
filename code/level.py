#!/usr/bin/python
# -*- coding: utf-8 -*-
import sys
from asyncio import timeout
import random

import pygame
from pygame import Surface, Rect
from pygame.font import Font

from code import entityFactory, entityMediator
from code.const import C_WHITE, WIN_HEIGHT, MENU_OPTION, EVENT_ENEMY, SPAWN_TIME
from code.entity import Entity
from code.entityFactory import EntityFactory
from code.entityMediator import EntityMediator


class Level:
    def __init__(self, window, name, game_mode):
        self.timeout = 20000 # 20 segundos
        self.window = window
        self.name = name
        self.game_mode = game_mode # Modo de jogo
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity('Level1Bg'))
        self.entity_list.append(EntityFactory.get_entity('Player1'))


        if game_mode in [MENU_OPTION[1],MENU_OPTION[2]]:
            self.entity_list.append(EntityFactory.get_entity('Player2'))
        pygame.time.set_timer(EVENT_ENEMY, SPAWN_TIME)


    def run(self):
        pygame.mixer_music.load(f'./assets/Level1BG.mp3')
        pygame.mixer_music.play(-1)
        pygame.mixer_music.set_volume(0.3)
        clock = pygame.time.Clock()
        while True:
            clock.tick(60)
            for ent in self.entity_list:
                self.window.blit(source= ent.surf, dest=ent.rect)
                ent.move()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_ENEMY:
                    choice = random.choice(('Enemy1','Enemy2'))
                    self.entity_list.append(EntityFactory.get_entity(choice)) # Pega na lista de entidades e imprime na tela o Enemy1

            self.level_text(14,f'{self.name} - Timeout: {self.timeout/1000:.1f}s', C_WHITE, (10,5))
            self.level_text(14,f'fps: {clock.get_fps()}', C_WHITE, (10,WIN_HEIGHT - 40))
            self.level_text(14,f'entidades: {len(self.entity_list)}', C_WHITE, (10,WIN_HEIGHT - 20))
            pygame.display.flip()
            EntityMediator.verifica_colisao(entity_list=self.entity_list)
            EntityMediator.verifica_vida(entity_list=self.entity_list)
        pass

    def level_text(self, text_size: int, text: str, text_color: tuple, text_position: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_position[0], top=text_position[1])
        self.window.blit(text_surf, text_rect)
