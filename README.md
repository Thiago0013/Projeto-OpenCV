# Processamento de Imagens com OpenCV

Este projeto consiste na implementação e aplicação de diferentes filtros de processamento digital de imagens, comparando métodos manuais via kernels de convolução com funções otimizadas da biblioteca OpenCV.

## Descrição da Atividade

A atividade está estruturada em duas frentes de processamento para imagens em escala de cinza:

1. **Implementação de Máscaras Manuais**:
   - Aplicação de filtros através de matrizes de convolução (Kernels).
   - Filtros implementados: Gaussiano (suavização), Roberts e Prewitt (detecção de bordas).

2. **Uso de Funções Nativas OpenCV**:
   - Aplicação de algoritmos de detecção de bordas de alto nível.
   - Funções utilizadas: Sobel, Laplacian e Canny.

## Pré-requisitos

Para executar o script, é necessário ter instalado:
- Python 3.x
- OpenCV
- NumPy
- Matplotlib

Instalação das dependências:
```bash
pip install opencv-python numpy matplotlib
