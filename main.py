import re

SOBRESCRITOS = str.maketrans("0123456789+-=()nxyz", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿˣʸᶻ")
SUBSCRITOS = str.maketrans("0123456789+-=()nxyz", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₙₓᵧ₂")

def converter_expoentes(match):
    conteudo = match.group(1)
    if conteudo in ["-1/2", "-½"]:
        return "⁻¹/²"
    if conteudo in ["1/2", "½"]:
        return "½"
    if "/" in conteudo:
        partes = conteudo.split("/")
        return "/".join(p.translate(SOBRESCRITOS) for p in partes)
    return conteudo.translate(SOBRESCRITOS)

def converter_subscritos(match):
    return match.group(1).translate(SUBSCRITOS)

def limpar_equacao(texto):
    # 1. Remove delimitadores e comandos de estilo (sem cortar chaves internas)
    texto = texto.replace("$$", "").replace("$", "")
    for cmd in [r'\mathbf', r'\textbf', r'\text', r'\mathrm', r'\displaystyle', r'\left', r'\right']:
        texto = texto.replace(cmd, '')

    # 2. Símbolos e frações prontas
    substituicoes = {
        r'\frac{1}{2}': '½',
        r'\frac{1}{3}': '⅓',
        r'\frac{2}{3}': '⅔',
        r'\frac{1}{4}': '¼',
        r'\frac{3}{4}': '¾',
        r'\cdot': '·',
        r'\times': '×',
        r'\div': '÷',
        r'\pm': '±',
        r'\approx': '≈',
        r'\neq': '≠',
        r'\leq': '≤',
        r'\geq': '≥',
        r'\infty': '∞',
        r'\pi': 'π',
        r'\theta': 'θ',
        r'\alpha': 'α',
        r'\beta': 'β',
        r'\gamma': 'γ',
        r'\Delta': 'Δ',
        r'\delta': 'δ',
        r'\lambda': 'λ',
        r'\sigma': 'σ',
        r'\sum': '∑',
        r'\int': '∫',
        r'\partial': '∂',
        r'\rightarrow': '→',
        r'\Rightarrow': '⇒',
    }
    for latex, uni in substituicoes.items():
        texto = texto.replace(latex, uni)

    # 3. Raiz quadrada: \sqrt{algo} -> √(algo)
    texto = re.sub(r'\\sqrt\{([^{}]*)\}', r'√(\1)', texto)

    # 4. Frações genéricas (com limite de 5 passos para nunca travar)
    for _ in range(5):
        if r'\frac{' not in texto:
            break
        texto = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1) / (\2)', texto)

    # 5. Expoentes (^{...} e ^x)
    texto = re.sub(r'\^\{([^{}]*)\}', converter_expoentes, texto)
    texto = re.sub(r'\^([0-9nxyz])', converter_expoentes, texto)

    # 6. Subscritos (_{...} e _x)
    texto = re.sub(r'_\{([^{}]*)\}', converter_subscritos, texto)
    texto = re.sub(r'_([0-9nxyz])', converter_subscritos, texto)

    # 7. Limpa chaves residuais e espaços duplos
    texto = texto.replace("{", "").replace("}", "")
    texto = re.sub(r'[ \t]+', ' ', texto).strip()
    return texto

def main():
    print("=== LIMPADOR DE EQUAÇÕES PARA UNICODE (UNIVERSAL) ===")
    print("Cola a equação e prime ENTER (ou escreve 'sair' para encerrar).\n")

    while True:
        entrada = input("Equação > ")
        
        if entrada.strip().lower() in ["sair", "exit", "q"]:
            print("Encerrado.")
            break
            
        if not entrada.strip():
            continue

        resultado = limpar_equacao(entrada)
        print(f"\n{resultado}\n")
        print("-" * 50)

if __name__ == "__main__":
    main()
