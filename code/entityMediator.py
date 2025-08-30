from code import entity
from code.enemy import Enemy
from code.entity import Entity


class EntityMediator:

    @staticmethod
    def __verifica_colisao_janela(ent: Entity):
        if isinstance(ent, Enemy):
            if ent.rect.right < 0:
                ent.health = 0
        pass

    @staticmethod
    def verifica_colisao(entity_list: list[Entity]):
        for i in range(len(entity_list)):
            test_entity = entity_list[i]
            EntityMediator.__verifica_colisao_janela(test_entity)


    @staticmethod
    def verifica_vida(entity_list: list[Entity]):
        for ent in entity_list:
            if ent.health <= 0:
                entity_list.remove(ent)


