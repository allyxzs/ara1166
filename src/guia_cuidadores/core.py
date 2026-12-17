
"""Plain-language caregiver glossary (EN/PT/ES). General information only."""
import unicodedata

def _norm(texto):
    texto = unicodedata.normalize("NFKD", str(texto).strip().lower())
    return "".join(c for c in texto if not unicodedata.combining(c))

# canonical -> (aliases, explanation[en,pt,es], steps[[en,pt,es], ...])
GLOSSARY = {
    "respite": (["respite", "respiro", "descanso do cuidador", "relevo"],
        ["Respite is a planned short break for the caregiver, while someone trusted takes over care.",
         "Respiro é uma pausa curta e planejada para quem cuida, enquanto alguém de confiança assume o cuidado.",
         "El respiro es una pausa corta y planificada para quien cuida, mientras alguien de confianza asume el cuidado."],
        [["Agree who covers, for how long, and what to do in an emergency.",
          "Combine quem cobre, por quanto tempo e o que fazer numa emergência.",
          "Acuerda quién cubre, por cuánto tiempo y qué hacer en una emergencia."],
         ["Use the break to rest, not only to run errands.",
          "Use a pausa para descansar, não só para resolver pendências.",
          "Usa la pausa para descansar, no solo para hacer recados."]]),
    "medication": (["medication", "medicacao", "medicacion", "remedio", "medicina"],
        ["Medication routines work best with a written schedule: name, dose, time and who gave it.",
         "Rotinas de medicação funcionam melhor com horário escrito: nome, dose, hora e quem deu.",
         "Las rutinas de medicación funcionan mejor con un horario escrito: nombre, dosis, hora y quién la dio."],
        [["Keep one updated list and bring it to appointments.",
          "Mantenha uma lista atualizada e leve às consultas.",
          "Mantén una lista actualizada y llévala a las citas."],
         ["Never change doses without the prescribing professional.",
          "Nunca mude doses sem o profissional que prescreveu.",
          "Nunca cambies dosis sin el profesional que las recetó."]]),
    "mobility": (["mobility", "mobilidade", "movilidad"],
        ["Mobility is how safely a person moves: standing, walking, stairs and transfers.",
         "Mobilidade é como a pessoa se move com segurança: levantar, andar, escadas e transferências.",
         "La movilidad es cómo se mueve una persona con seguridad: levantarse, caminar, escaleras y traslados."],
        [["Clear paths, good light and firm handholds reduce falls.",
          "Caminhos livres, boa luz e apoios firmes reduzem quedas.",
          "Caminos libres, buena luz y apoyos firmes reducen caídas."],
         ["Ask a physiotherapist before new exercises or equipment.",
          "Pergunte a um fisioterapeuta antes de novos exercícios ou equipamentos.",
          "Pregunta a un fisioterapeuta antes de nuevos ejercicios o equipos."]]),
    "hydration": (["hydration", "hidratacao", "hidratacion", "agua"],
        ["Hydration means enough fluids across the day; thirst is not always a reliable signal in older adults.",
         "Hidratação é líquido suficiente ao longo do dia; a sede nem sempre é sinal confiável em idosos.",
         "La hidratación es líquido suficiente durante el día; la sed no siempre es una señal confiable en adultos mayores."],
        [["Offer small amounts often and note them down.",
          "Ofereça pequenas quantidades com frequência e anote.",
          "Ofrece pequeñas cantidades con frecuencia y anótalas."],
         ["Ask the health team about fluid limits for heart or kidney conditions.",
          "Pergunte à equipe de saúde sobre limites de líquido em condições cardíacas ou renais.",
          "Pregunta al equipo de salud sobre límites de líquido en condiciones cardíacas o renales."]]),
    "appointment": (["appointment", "consulta", "cita"],
        ["An appointment goes better with a short list: symptoms, medication list and your top questions.",
         "Uma consulta rende mais com lista curta: sintomas, lista de medicação e perguntas principais.",
         "Una cita sale mejor con una lista corta: síntomas, lista de medicación y preguntas principales."],
        [["Write what changed since the last visit, with dates.",
          "Escreva o que mudou desde a última visita, com datas.",
          "Escribe qué cambió desde la última visita, con fechas."],
         ["Confirm the next steps before leaving the room.",
          "Confirme os próximos passos antes de sair da sala.",
          "Confirma los próximos pasos antes de salir de la sala."]]),
    "support network": (["support network", "rede de apoio", "red de apoyo", "apoio", "apoyo"],
        ["A support network is the people and services who share care tasks, so one person is not alone.",
         "Rede de apoio são as pessoas e serviços que dividem as tarefas de cuidado, para ninguém ficar sozinho.",
         "La red de apoyo son las personas y servicios que comparten las tareas de cuidado, para que nadie esté solo."],
        [["List tasks and match each to a person or service.",
          "Liste as tarefas e ligue cada uma a uma pessoa ou serviço.",
          "Lista las tareas y asigna cada una a una persona o servicio."],
         ["Review the list monthly; needs change.",
          "Revise a lista todo mês; as necessidades mudam.",
          "Revisa la lista cada mes; las necesidades cambian."]]),
}
ALIASES = {}
for _canon, (_aliases, _exp, _steps) in GLOSSARY.items():
    for _alias in _aliases:
        ALIASES[_norm(_alias)] = _canon

def explain(term, familiarity=2):
    familiarity = int(familiarity)
    if not 1 <= familiarity <= 5:
        raise ValueError("familiarity must be 1-5")
    canon = ALIASES.get(_norm(term))
    if canon is None:
        return {"score": 35, "found": False, "term": str(term),
                "headline": {"en": "Term not in the guide yet", "pt": "Termo ainda não está no guia",
                             "es": "El término aún no está en la guía"},
                "items": [{"en": "Try: respite, medication, mobility, hydration, appointment, support network.",
                           "pt": "Tente: respiro, medicação, mobilidade, hidratação, consulta, rede de apoio.",
                           "es": "Prueba: respiro, medicación, movilidad, hidratación, cita, red de apoyo."},
                          {"en": "For anything about diagnosis or treatment, ask a health professional.",
                           "pt": "Para diagnóstico ou tratamento, pergunte a um profissional de saúde.",
                           "es": "Para diagnóstico o tratamiento, pregunta a un profesional de salud."}],
                "metrics": {"term": str(term), "found": "false", "familiarity": familiarity}}
    _aliases, exp, steps = GLOSSARY[canon]
    score = 60 + familiarity * 8
    items = [{"en": exp[0], "pt": exp[1], "es": exp[2]}]
    items += [{"en": s[0], "pt": s[1], "es": s[2]} for s in steps]
    return {"score": score, "found": True, "term": canon,
            "headline": {"en": f"Plain words: {canon}", "pt": f"Palavras simples: {canon}",
                         "es": f"Palabras simples: {canon}"},
            "items": items,
            "metrics": {"term": canon, "found": "true", "familiarity": familiarity}}

def demo():
    return explain("respite", 2)

def grafico_svg():
    barras = [("Clarity", 76), ("Familiarity", 40), ("Terms", 60), ("Steps", 85)]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 420">',
           '<rect width="720" height="420" fill="#1c0a0d"/>',
           '<text x="36" y="52" fill="#ff7b7b" font-family="sans-serif" font-size="27" font-weight="700">ARA 1166 - Caregiver Guide (demo)</text>']
    for i, (rotulo, valor) in enumerate(barras):
        y = 96 + i * 76
        w = valor * 5
        out.append(f'<text x="36" y="{y + 24}" fill="#f4f6fb" font-family="sans-serif" font-size="19">{rotulo}</text>')
        out.append(f'<rect x="190" y="{y}" width="{w}" height="34" rx="10" fill="#ff7b7b"/>')
        out.append(f'<text x="{202 + w}" y="{y + 24}" fill="#ffb3ab" font-family="sans-serif" font-size="19">{valor}%</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
