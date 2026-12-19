<h1 align="center">
  <img src="assets/Player1.png" alt="" height="40" />
  Combat Stars
</h1>

<p align="center">
  Jogo 2D de nave em estilo arcade, feito em Python com Pygame.<br />
  Duas fases, para 1 ou 2 jogadores no mesmo teclado, e placar salvo em SQLite.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Pygame-2.6.1-1a1b27?style=for-the-badge" alt="Pygame 2.6.1" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
</p>

<p align="center">
  <img src="assets/Screenshot%202025-09-01%20003113.png" alt="Menu do jogo" width="48%" />
  <img src="assets/Screenshot%202025-09-01%20003131.png" alt="Nave do jogador enfrentando inimigos na fase 1" width="48%" />
</p>

## Como jogar

Sobreviva 20 segundos em cada uma das duas fases e destrua o máximo de inimigos que conseguir.

- Cada nave começa com 300 de vida.
- Tiro inimigo tira vida. Encostar em um inimigo destrói a nave na hora.
- Quem chega ao fim da segunda fase digita um nome de 4 caracteres e entra no placar, que mostra os 10 melhores.

### Controles

| Ação | Jogador 1 | Jogador 2 |
|---|---|---|
| Mover | Setas | `W` `A` `S` `D` |
| Atirar (segure) | `Ctrl` direito | `Ctrl` esquerdo |

No menu, use as setas e `Enter`. Para sair do placar, `Esc`.

### Modos

| Modo | Pontuação que vai para o placar |
|---|---|
| 1 jogador | A do jogador |
| 2 jogadores, cooperativo | A média dos dois |
| 2 jogadores, competitivo | A do jogador que fez mais pontos |

### Inimigos

| | Vida | Dano do tiro | Pontos |
|---|---|---|---|
| <img src="assets/Enemy1.png" alt="Inimigo 1" height="48" /> | 60 | 30 | 100 |
| <img src="assets/Enemy2.png" alt="Inimigo 2" height="48" /> | 120 | 40 | 125 |

## Como rodar

Testado no Windows com Python 3.13.

```bash
git clone https://github.com/mATHxa/FirstGame2D_Python.git
cd FirstGame2D_Python
pip install pygame==2.6.1
python main.py
```

Rode a partir da pasta do projeto, porque o jogo procura as imagens e os sons em `./assets`.

## Como o código está organizado

```text
main.py                  inicia o jogo
code/
  game.py                alterna entre menu, fases e placar
  menu.py                menu inicial
  level.py               laço de cada fase: desenho, eventos e tempo
  entity.py              classe base de tudo que aparece na fase
  player.py, enemy.py    naves
  playerShot.py, enemyShot.py   tiros
  background.py          fundo em movimento
  entityFactory.py       cria as entidades (padrão Factory)
  entityMediator.py      colisões, vida e pontos (padrão Mediator)
  score.py, DBProxy.py   placar e acesso ao SQLite
  const.py               velocidades, vidas, danos, teclas e tempos
assets/                  imagens, sons e fontes
```

Para mudar a dificuldade, comece por `code/const.py`.

## Sobre o projeto

Trabalho da faculdade de Análise e Desenvolvimento de Sistemas. Sugestões e correções são bem-vindas.

Feito por [mATHxa](https://github.com/mATHxa) · [LinkedIn](https://www.linkedin.com/in/mateussilvads/)
