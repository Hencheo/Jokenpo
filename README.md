# 🎮 Pedra, Papel ou Tesoura

Um jogo clássico de Pedra, Papel ou Tesoura implementado em Python para jogar contra o computador!

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

## 📖 Sobre

Este é um projeto simples desenvolvido como exercício de programação em Python. O jogo permite que você jogue contra o computador, que faz escolhas aleatórias, enquanto o placar é mantido durante a sessão.

## 🎯 Funcionalidades

- ✅ Jogue contra o computador
- ✅ Placar persistente durante a sessão
- ✅ Validação de entrada do usuário
- ✅ Interface limpa no terminal
- ✅ Opção de jogar múltiplas rodadas

## 🚀 Como Jogar

### Pré-requisitos

- Python 3.x instalado

### Executando o jogo

```bash
python main.py
```

### Regras

| Escolha | Ganha de |
|---------|----------|
| 🪨 Pedra | ✂️ Tesoura |
| 📄 Papel | 🪨 Pedra |
| ✂️ Tesoura | 📄 Papel |

### Comandos

- Digite `0` para **Pedra**
- Digite `1` para **Papel**
- Digite `2` para **Tesoura**
- Digite `s` para jogar novamente ou `n` para sair

## 📁 Estrutura do Projeto

```
pedra_papel_tesoura/
├── main.py      # Código principal do jogo
└── README.md    # Este arquivo
```

## 🧠 Lógica do Jogo

O jogo utiliza uma fórmula matemática elegante para determinar o vencedor:

```python
(jogador - computador) % 3 == 1  # Jogador vence
```

Esta fórmula funciona porque as escolhas formam um ciclo onde cada opção vence a anterior:
- Papel (1) → Pedra (0)
- Tesoura (2) → Papel (1)
- Pedra (0) → Tesoura (2)

## 📸 Preview

```
=========================================
BEM-VINDO AO JOGO PEDRA, PAPEL OU TESOURA
=========================================
PLACAR:
Eu: 2
Computador: 1
=========================================

Escolha sua jogada:
0 - pedra | 1 - papel | 2 - tesoura
```

## 📝 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar!

---

Feito com ❤️ como exercício de Python
