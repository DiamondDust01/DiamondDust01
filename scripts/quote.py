#!/usr/bin/env python3
"""Escolhe a frase do dia (rotação diária) e gera os cards SVG (PT/EN, tema escuro/claro).

As frases em português são traduções livres das originais."""
import datetime, os, textwrap, random
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")

# (inglês, português, autor); nas frases originalmente em português, a versão em inglês é tradução livre
QUOTES = [
    ("The best way to predict the future is to invent it.", "A melhor maneira de prever o futuro é inventá-lo.", "Alan Kay"),
    ("Talk is cheap. Show me the code.", "Falar é fácil. Mostre-me o código.", "Linus Torvalds"),
    ("Programs must be written for people to read, and only incidentally for machines to execute.", "Programas devem ser escritos para pessoas lerem e, apenas incidentalmente, para máquinas executarem.", "Abelson & Sussman, SICP"),
    ("Premature optimization is the root of all evil.", "A otimização prematura é a raiz de todo o mal.", "Donald Knuth"),
    ("Science is what we understand well enough to explain to a computer. Art is everything else we do.", "Ciência é o que entendemos bem o bastante para explicar a um computador. Arte é todo o resto que fazemos.", "Donald Knuth"),
    ("Beware of bugs in the above code; I have only proved it correct, not tried it.", "Cuidado com bugs no código acima; apenas provei que está correto, não o testei.", "Donald Knuth"),
    ("Simplicity is prerequisite for reliability.", "A simplicidade é pré-requisito para a confiabilidade.", "Edsger W. Dijkstra"),
    ("Program testing can be used to show the presence of bugs, but never to show their absence!", "Testes de programa podem mostrar a presença de bugs, mas nunca a sua ausência!", "Edsger W. Dijkstra"),
    ("Simplicity is a great virtue but it requires hard work to achieve it and education to appreciate it.", "A simplicidade é uma grande virtude, mas exige trabalho duro para ser alcançada e educação para ser apreciada.", "Edsger W. Dijkstra"),
    ("The question of whether machines can think is about as relevant as the question of whether submarines can swim.", "Perguntar se máquinas pensam é tão relevante quanto perguntar se submarinos nadam.", "Edsger W. Dijkstra"),
    ("All models are wrong, but some are useful.", "Todos os modelos estão errados, mas alguns são úteis.", "George Box"),
    ("The purpose of computing is insight, not numbers.", "O propósito da computação é o discernimento, não os números.", "Richard Hamming"),
    ("In science, if you know what you are doing, you should not be doing it. In engineering, if you do not know what you are doing, you should not be doing it.", "Na ciência, se você sabe o que está fazendo, não deveria estar fazendo. Na engenharia, se você não sabe o que está fazendo, não deveria estar fazendo.", "Richard Hamming"),
    ("The important thing is not to stop questioning.", "O importante é não parar de questionar.", "Albert Einstein"),
    ("Imagination is more important than knowledge.", "A imaginação é mais importante que o conhecimento.", "Albert Einstein"),
    ("Curiosity has its own reason for existing.", "A curiosidade tem a sua própria razão de existir.", "Albert Einstein"),
    ("If I have seen further, it is by standing on the shoulders of giants.", "Se enxerguei mais longe, foi por estar sobre os ombros de gigantes.", "Isaac Newton"),
    ("Make it work, make it right, make it fast.", "Faça funcionar, faça certo, faça rápido.", "Kent Beck"),
    ("Errors should never pass silently.", "Erros nunca devem passar em silêncio.", "The Zen of Python"),
    ("Simple is better than complex.", "O simples é melhor que o complexo.", "The Zen of Python"),
    ("Readability counts.", "Legibilidade conta.", "The Zen of Python"),
    ("Explicit is better than implicit.", "O explícito é melhor que o implícito.", "The Zen of Python"),
    ("Beautiful is better than ugly.", "Bonito é melhor que feio.", "The Zen of Python"),
    ("Flat is better than nested.", "Plano é melhor que aninhado.", "The Zen of Python"),
    ("Now is better than never.", "Agora é melhor que nunca.", "The Zen of Python"),
    ("In the face of ambiguity, refuse the temptation to guess.", "Diante da ambiguidade, recuse a tentação de adivinhar.", "The Zen of Python"),
    ("If the implementation is hard to explain, it's a bad idea.", "Se a implementação é difícil de explicar, é uma má ideia.", "The Zen of Python"),
    ("Torture the data, and it will confess to anything.", "Torture os dados e eles confessarão qualquer coisa.", "Ronald Coase"),
    ("Debugging is twice as hard as writing the code in the first place. Therefore, if you write the code as cleverly as possible, you are, by definition, not smart enough to debug it.", "Depurar é duas vezes mais difícil que escrever o código. Portanto, se você escreve o código da forma mais esperta possível, não é, por definição, esperto o bastante para depurá-lo.", "Brian Kernighan"),
    ("Controlling complexity is the essence of computer programming.", "Controlar a complexidade é a essência da programação de computadores.", "Brian Kernighan"),
    ("The most effective debugging tool is still careful thought, coupled with judiciously placed print statements.", "A ferramenta de depuração mais eficaz continua sendo o pensamento cuidadoso, junto com prints bem colocados.", "Brian Kernighan"),
    ("Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", "Qualquer tolo escreve código que um computador entende. Bons programadores escrevem código que humanos entendem.", "Martin Fowler"),
    ("Adding manpower to a late software project makes it later.", "Adicionar pessoas a um projeto de software atrasado o atrasa ainda mais.", "Fred Brooks"),
    ("The most dangerous phrase in the language is: we've always done it this way.", "A frase mais perigosa do idioma é: sempre fizemos assim.", "Grace Hopper"),
    ("A ship in port is safe, but that's not what ships are built for.", "Um navio no porto está seguro, mas não é para isso que os navios são feitos.", "Grace Hopper"),
    ("We can only see a short distance ahead, but we can see plenty there that needs to be done.", "Só enxergamos um pouco à frente, mas vemos ali muita coisa que precisa ser feita.", "Alan Turing"),
    ("The Analytical Engine has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform.", "A Máquina Analítica não tem pretensão alguma de criar o que quer que seja. Ela faz tudo o que soubermos ordenar que execute.", "Ada Lovelace"),
    ("There are two ways of constructing a software design: one way is to make it so simple that there are obviously no deficiencies, and the other is to make it so complicated that there are no obvious deficiencies.", "Há duas formas de construir um software: torná-lo tão simples que obviamente não tenha falhas, ou tão complicado que não tenha falhas óbvias.", "Tony Hoare"),
    ("There are only two kinds of languages: the ones people complain about and the ones nobody uses.", "Há apenas dois tipos de linguagens: as de que as pessoas reclamam e as que ninguém usa.", "Bjarne Stroustrup"),
    ("When in doubt, use brute force.", "Na dúvida, use força bruta.", "Ken Thompson"),
    ("A little copying is better than a little dependency.", "Um pouco de cópia é melhor que um pouco de dependência.", "Rob Pike"),
    ("Clear is better than clever.", "Claro é melhor que esperto.", "Rob Pike"),
    ("Write programs that do one thing and do it well.", "Escreva programas que fazem uma coisa e a fazem bem.", "Doug McIlroy"),
    ("A distributed system is one in which the failure of a computer you didn't even know existed can render your own computer unusable.", "Um sistema distribuído é aquele em que a falha de um computador que você nem sabia que existia pode deixar o seu inutilizável.", "Leslie Lamport"),
    ("Stay hungry. Stay foolish.", "Continue faminto. Continue insensato.", "Steve Jobs"),
    ("Design is not just what it looks like and feels like. Design is how it works.", "Design não é só como parece e como se sente. Design é como funciona.", "Steve Jobs"),
    ("The three chief virtues of a programmer are: laziness, impatience and hubris.", "As três principais virtudes de um programador são: preguiça, impaciência e arrogância.", "Larry Wall"),
    ("Easy things should be easy, and hard things should be possible.", "Coisas fáceis devem ser fáceis, e coisas difíceis devem ser possíveis.", "Larry Wall"),
    ("Code is read much more often than it is written.", "O código é lido muito mais vezes do que é escrito.", "Guido van Rossum"),
    ("Given enough eyeballs, all bugs are shallow.", "Com olhos suficientes, todos os bugs são superficiais.", "Eric S. Raymond"),
    ("There are only two hard things in Computer Science: cache invalidation and naming things.", "Há só duas coisas difíceis na Ciência da Computação: invalidar cache e dar nomes às coisas.", "Phil Karlton"),
    ("The first 90% of the code accounts for the first 90% of the development time. The remaining 10% of the code accounts for the other 90% of the development time.", "Os primeiros 90% do código levam os primeiros 90% do tempo de desenvolvimento. Os 10% restantes levam os outros 90%.", "Tom Cargill"),
    ("It always takes longer than you expect, even when you take into account Hofstadter's Law.", "Sempre leva mais tempo do que você espera, mesmo levando em conta a Lei de Hofstadter.", "Douglas Hofstadter"),
    ("When a measure becomes a target, it ceases to be a good measure.", "Quando uma medida vira meta, ela deixa de ser uma boa medida.", "Marilyn Strathern"),
    ("Be conservative in what you do, be liberal in what you accept from others.", "Seja conservador no que você faz e liberal no que aceita dos outros.", "Jon Postel"),
    ("A complex system that works is invariably found to have evolved from a simple system that worked.", "Um sistema complexo que funciona sempre evoluiu de um sistema simples que funcionava.", "John Gall"),
    ("Work expands so as to fill the time available for its completion.", "O trabalho se expande até preencher o tempo disponível para sua conclusão.", "C. Northcote Parkinson"),
    ("A language that doesn't affect the way you think about programming is not worth knowing.", "Uma linguagem que não muda a sua forma de pensar sobre programação não vale a pena ser aprendida.", "Alan Perlis"),
    ("Simplicity does not precede complexity, but follows it.", "A simplicidade não precede a complexidade, mas a segue.", "Alan Perlis"),
    ("Everything should be built top-down, except the first time.", "Tudo deve ser construído de cima para baixo, exceto da primeira vez.", "Alan Perlis"),
    ("The best thing about being a statistician is that you get to play in everyone's backyard.", "O melhor de ser estatístico é poder brincar no quintal de todo mundo.", "John Tukey"),
    ("Far better an approximate answer to the right question than an exact answer to the wrong question.", "Muito melhor uma resposta aproximada para a pergunta certa do que uma resposta exata para a pergunta errada.", "John Tukey"),
    ("The combination of some data and an aching desire for an answer does not ensure that a reasonable answer can be extracted from a given body of data.", "Alguns dados e um desejo ardente por uma resposta não garantem que uma resposta razoável possa ser extraída desses dados.", "John Tukey"),
    ("To consult the statistician after an experiment is finished is often merely to ask him to conduct a post mortem examination.", "Consultar o estatístico depois que o experimento terminou costuma ser só pedir-lhe um exame post mortem.", "R. A. Fisher"),
    ("To understand God's thoughts we must study statistics, for these are the measure of his purpose.", "Para entender os pensamentos de Deus, devemos estudar estatística, pois ela mede o seu propósito.", "Florence Nightingale"),
    ("It is a capital mistake to theorise before one has data.", "É um erro capital teorizar antes de ter dados.", "Arthur Conan Doyle"),
    ("Data! data! data! I can't make bricks without clay.", "Dados! dados! dados! Não consigo fazer tijolos sem barro.", "Arthur Conan Doyle"),
    ("Extraordinary claims require extraordinary evidence.", "Afirmações extraordinárias exigem evidências extraordinárias.", "Carl Sagan"),
    ("Science is a way of thinking much more than it is a body of knowledge.", "A ciência é muito mais uma forma de pensar do que um conjunto de conhecimentos.", "Carl Sagan"),
    ("The first principle is that you must not fool yourself, and you are the easiest person to fool.", "O primeiro princípio é não enganar a si mesmo, e você é a pessoa mais fácil de enganar.", "Richard Feynman"),
    ("What I cannot create, I do not understand.", "O que não consigo criar, não entendo.", "Richard Feynman"),
    ("Reality must take precedence over public relations, for nature cannot be fooled.", "A realidade deve ter precedência sobre as relações públicas, pois a natureza não pode ser enganada.", "Richard Feynman"),
    ("Chance favors only the prepared mind.", "O acaso favorece apenas a mente preparada.", "Louis Pasteur"),
    ("Knowledge is power.", "Conhecimento é poder.", "Francis Bacon"),
    ("Any sufficiently advanced technology is indistinguishable from magic.", "Qualquer tecnologia suficientemente avançada é indistinguível de magia.", "Arthur C. Clarke"),
    ("The only way of discovering the limits of the possible is to venture a little way past them into the impossible.", "A única forma de descobrir os limites do possível é aventurar-se um pouco além deles, rumo ao impossível.", "Arthur C. Clarke"),
    ("No one educates anyone, no one educates themselves, people educate each other, mediated by the world.", "Ninguém educa ninguém, ninguém educa a si mesmo, os homens se educam entre si, mediatizados pelo mundo.", "Paulo Freire"),
    ("To teach is not to transfer knowledge, but to create the possibilities for its own production or construction.", "Ensinar não é transferir conhecimento, mas criar as possibilidades para a sua própria produção ou a sua construção.", "Paulo Freire"),
    ("A master is not one who always teaches, but one who suddenly learns.", "Mestre não é quem sempre ensina, mas quem de repente aprende.", "Guimarães Rosa"),
    ("What life wants from us is courage.", "O que a vida quer da gente é coragem.", "Guimarães Rosa"),
    ("In the middle of the road there was a stone, there was a stone in the middle of the road.", "No meio do caminho tinha uma pedra, tinha uma pedra no meio do caminho.", "Carlos Drummond de Andrade"),
    ("Everything is worth it if the soul is not small.", "Tudo vale a pena se a alma não é pequena.", "Fernando Pessoa"),
    ("A journey of a thousand miles begins with a single step.", "Uma jornada de mil milhas começa com um único passo.", "Lao Tzu"),
    ("The impediment to action advances action. What stands in the way becomes the way.", "O obstáculo à ação faz avançar a ação. O que está no caminho torna-se o caminho.", "Marcus Aurelius"),
    ("Ever tried. Ever failed. No matter. Try again. Fail again. Fail better.", "Sempre tentou. Sempre fracassou. Não importa. Tente de novo. Fracasse de novo. Fracasse melhor.", "Samuel Beckett"),
    ("Doubt is not a pleasant condition, but certainty is an absurd one.", "A dúvida não é uma condição agradável, mas a certeza é absurda.", "Voltaire"),
    ("The trouble with the world is that the stupid are cocksure and the intelligent are full of doubt.", "O problema do mundo é que os tolos têm certeza de tudo e os inteligentes estão cheios de dúvidas.", "Bertrand Russell"),
    ("In the midst of winter, I found there was, within me, an invincible summer.", "No meio do inverno, descobri que havia em mim um verão invencível.", "Albert Camus"),
    ("Sapere aude! Have courage to use your own understanding!", "Sapere aude! Tenha coragem de usar o seu próprio entendimento!", "Immanuel Kant"),
    ("I think, therefore I am.", "Penso, logo existo.", "René Descartes"),
    ("It is not necessary to change. Survival is not mandatory.", "Não é necessário mudar. A sobrevivência não é obrigatória.", "W. Edwards Deming"),
]

LANGS = {
    "pt": dict(idx=1, label="FRASE DO DIA", suffix=""),
    "en": dict(idx=0, label="QUOTE OF THE DAY", suffix="-en"),
}
THEMES = {
    "dark": dict(bg1="#ffffff", bg2="#f8fbff", stroke="#9eafbf", label="#165a91", text="#24292f", muted="#57606a", rule="#d6e5f4", shadow=".18"),
    "light": dict(bg1="#ffffff", bg2="#fcfdff", stroke="#cbd5e1", label="#0969da", text="#24292f", muted="#57606a", rule="#dbeafe", shadow=".12"),
}
FONT = "Segoe Script, Brush Script MT, cursive"

def torn_outline(width, height):
    rng = random.Random(width * 1000 + height)
    points = [(14, 13)]
    x = 14
    while x < width - 50:
        x = min(width - 14, x + rng.randint(24, 39))
        points.append((x, 13 + rng.randint(-5, 5)))
    points[-1] = (width - 14, 13)

    y = 13
    while y < height - 23:
        y = min(height - 12, y + rng.randint(12, 19))
        points.append((width - 14 + rng.randint(-4, 4), y))

    x = width - 14
    while x > 40:
        x = max(14, x - rng.randint(24, 39))
        points.append((x, height - 12 + rng.randint(-5, 5)))
    points.append((14, height - 12))

    y = height - 12
    while y > 24:
        y = max(13, y - rng.randint(12, 19))
        points.append((14 + rng.randint(-4, 4), y))

    return "M" + " ".join(
        f"{x} {y}" if i == 0 else f"L{x} {y}"
        for i, (x, y) in enumerate(points)
    ) + "Z"

def render(text, author, label, t):
    lines = textwrap.wrap(text, 60)
    W, top, lh = 900, 66, 25
    H = top + lh * len(lines) + 46
    outline = torn_outline(W, H)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">',
           f'  <title id="title">{escape(label)}</title>',
           f'  <desc id="description">{escape(text)} — {escape(author)}</desc>',
           f'  <defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
           f'<pattern id="rules" width="{W}" height="{lh}" patternUnits="userSpaceOnUse" patternTransform="translate(0 30.5)"><path d="M0 24.5H{W}" stroke="{t["rule"]}" stroke-width="1"/></pattern>'
           f'<clipPath id="paper-clip" clipPathUnits="userSpaceOnUse"><path d="{outline}"/></clipPath>'
           '</defs>',
           f'  <path d="{outline}" transform="translate(0 3)" fill="#000" opacity="{t["shadow"]}"/>',
           f'  <path d="{outline}" fill="url(#bg)"/>',
           f'  <rect width="{W}" height="{H}" fill="url(#rules)" clip-path="url(#paper-clip)"/>',
           f'  <path d="{outline}" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linejoin="round"/>',
           f'  <text x="48" y="38" fill="{t["label"]}" font-family="{FONT}" font-size="14" font-weight="600" letter-spacing=".5">{escape(label)}</text>']
    for i, ln in enumerate(lines):
        pre = "“" if i == 0 else ""
        post = "”" if i == len(lines) - 1 else ""
        out.append(f'  <text x="48" y="{top + 8 + i*lh}" fill="{t["text"]}" font-family="{FONT}" font-size="18">{pre}{escape(ln)}{post}</text>')
    out.append(f'  <text x="{W-32}" y="{H-22}" fill="{t["muted"]}" font-family="{FONT}" font-size="15" text-anchor="end">— {escape(author)}</text>')
    out.append('</svg>\n')
    return "\n".join(out)

def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    q = QUOTES[today.toordinal() % len(QUOTES)]
    os.makedirs(OUT, exist_ok=True)
    for L in LANGS.values():
        for name, t in THEMES.items():
            with open(os.path.join(OUT, f"quote-{name}{L['suffix']}.svg"), "w", encoding="utf-8") as f:
                f.write(render(q[L["idx"]], q[2], L["label"], t))
    print(today, "->", q[0], "-", q[2])

if __name__ == "__main__":
    main()
