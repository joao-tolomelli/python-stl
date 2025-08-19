import tkinter as tk
from tkinter import filedialog
from stl import mesh
import trimesh
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def detectar_unidade(max_dim):
    if max_dim > 1000:
        return "m"
    elif max_dim < 1:
        return "m"
    elif max_dim < 10:
        return "cm"
    else:
        return "mm"

def converter_para_cm(valor, unidade):
    if unidade == "mm":
        return valor / 10
    elif unidade == "cm":
        return valor
    elif unidade == "m":
        return valor * 100
    else:
        raise ValueError("Unidade desconhecida.")

def medir_dimensoes(arquivo_stl: str):
    modelo = mesh.Mesh.from_file(arquivo_stl)

    x_min, x_max = modelo.x.min(), modelo.x.max()
    y_min, y_max = modelo.y.min(), modelo.y.max()
    z_min, z_max = modelo.z.min(), modelo.z.max()

    largura = x_max - x_min
    comprimento = y_max - y_min
    altura = z_max - z_min

    maior_dim = max(largura, comprimento, altura)
    unidade = detectar_unidade(maior_dim)

    largura_cm = converter_para_cm(largura, unidade)
    comprimento_cm = converter_para_cm(comprimento, unidade)
    altura_cm = converter_para_cm(altura, unidade)

    return largura_cm, comprimento_cm, altura_cm, unidade, (x_min, x_max, y_min, y_max, z_min, z_max)

def visualizar_modelo(arquivo_stl, dims, bbox):
    largura, comprimento, altura, unidade, (x_min, x_max, y_min, y_max, z_min, z_max) = dims

    modelo = trimesh.load_mesh(arquivo_stl)

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    # Adiciona malha STL
    faces = Poly3DCollection(modelo.triangles, alpha=0.3)
    ax.add_collection3d(faces)

    # Ajusta limites
    ax.set_xlim([x_min, x_max])
    ax.set_ylim([y_min, y_max])
    ax.set_zlim([z_min, z_max])

    # Fator de escala para deixar setas maiores
    escala = 1.2  

    # Régua X
    ax.quiver(x_min, y_min, z_min, largura*escala, 0, 0, color="r", linewidth=2)
    ax.text(x_min + largura/2, y_min, z_min, "X", color="r", fontsize=12, weight="bold")

    # Régua Y
    ax.quiver(x_min, y_min, z_min, 0, comprimento*escala, 0, color="g", linewidth=2)
    ax.text(x_min, y_min + comprimento/2, z_min, "Y", color="g", fontsize=12, weight="bold")

    # Régua Z
    ax.quiver(x_min, y_min, z_min, 0, 0, altura*escala, color="b", linewidth=2)
    ax.text(x_min, y_min, z_min + altura/2, "Z", color="b", fontsize=12, weight="bold")

    # Labels dos eixos
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    # Título
    plt.title("Modelo STL com dimensões (em cm)")

    # Legenda abaixo do gráfico
    legenda = f"X: {largura:.2f} cm   |   Y: {comprimento:.2f} cm   |   Z: {altura:.2f} cm"
    plt.figtext(0.5, 0.02, legenda, ha="center", fontsize=12, weight="bold")

    plt.show()

def escolher_arquivo():
    arquivo = filedialog.askopenfilename(filetypes=[("STL files", "*.stl")])
    if not arquivo:
        return

    largura, comprimento, altura, unidade, bbox = medir_dimensoes(arquivo)
    visualizar_modelo(arquivo, (largura, comprimento, altura, unidade, bbox), bbox)

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # esconde janela principal
    escolher_arquivo()
