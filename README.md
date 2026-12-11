# Limpador de Equações (LaTeX para Unicode)

Script simples em Python que fiz para facilitar minhas anotações de faculdade no Obsidian. 

Quando a gente copia fórmulas matemáticas de PDFs, listas de exercícios ou chats, elas costumam vir cheias de código LaTeX (`\frac`, `^2`, `\sqrt`, etc.). Como eu queria colar as equações em texto limpo sem perder o visual dos expoentes e frações (tipo `²`, `½`, `⁻¹`), montei esse conversor usando apenas regex e caracteres Unicode.

## Exemplo do que ele faz

**O que eu copio:**
```latex
$$\mathbf{\frac{dy}{dx} = \frac{3x - 2}{\sqrt{3x^2 - 4x + 6}}}$$
