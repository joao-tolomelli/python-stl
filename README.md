# Ferramenta para medir arquivos STL com Python

## Descrição

Esta é uma pequena ferramenta em Python que permite medir rapidamente as dimensões de arquivos STL.  
O programa abre uma interface gráfica para selecionar o arquivo STL e exibe o modelo 3D com setas indicando os eixos X, Y e Z.  
Abaixo do gráfico, uma legenda mostra as medidas em centímetros.

---

## Funcionalidades

- Abrir arquivos `.stl` via interface gráfica.
- Medir largura (X), comprimento (Y) e altura (Z) do modelo.
- Exibir o modelo 3D com setas indicando os eixos.
- Legenda com as medidas em centímetros.
- Detecção automática da unidade do STL (mm, cm ou m).

---

## Requisitos

- Python 3.7 ou superior
- Bibliotecas Python:
  - `numpy`
  - `numpy-stl`
  - `trimesh`
  - `matplotlib`
  - `tkinter` (geralmente já incluso no Python)

---

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/joao-tolomelli/python-stl.git
cd python-stl
```

2. Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Uso

Execute o script principal:
```bash
python medir_stl_gui.py
```

Escolha o arquivo STL na janela que será aberta.

O programa exibirá o modelo 3D com setas nos eixos X, Y e Z.

A legenda abaixo do gráfico mostrará as dimensões em centímetros.
