#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
import sys
from pygame import Rect, Surface
from pygame.font import Font

from code.const import MENU_OPTION, C_WHITE, C_YELLOW, WIN_WIDTH


class Menu:
    def __init__(self,window):
        self.window = window

        # Faz o loading da imagem do menu
        self.surf = pygame.image.load('./assets/BG.png')
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0

        # Faz o loading da musica do menu
        pygame.mixer_music.load('./assets/SoundMenu.mp3')
        pygame.mixer_music.play(-1)
        pygame.mixer_music.set_volume(0.3)
        while True:
            self.window.blit(source=self.surf, dest=self.rect)\
            # Implementa o nome do jogo no menu
            self.menu_text(50, "Combat", (255,128,0), ((WIN_WIDTH / 2), 30))
            self.menu_text(50, "Stars", (255,128,0), ((WIN_WIDTH / 2), 90))


            for i in range(len(MENU_OPTION)):
                if i == menu_option: # Mudar a cor da opção selecionada
                    self.menu_text(20, MENU_OPTION[i], C_YELLOW, ((WIN_WIDTH / 2), 160 + 30 * i))
                else:
                    self.menu_text(20, MENU_OPTION[i], C_WHITE, ((WIN_WIDTH / 2), 160 + 30 * i))

            pygame.display.flip()

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # Close Windown
                    sys.exit()  # End Pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: # Comando para clicar para baixo no menu
                        if menu_option < len(MENU_OPTION) -1:
                            menu_option +=1
                        else:
                            menu_option = 0
                    if event.key == pygame.K_UP: # Comando para clicar para cima no menu
                        if menu_option > 0:
                            menu_option -=1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN: # Enter
                        return MENU_OPTION[menu_option]




    def menu_text(self,text_size: int,text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name='Lucida Sans Typewriter', size= text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf,dest= text_rect)