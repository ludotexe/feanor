```text
                                    .
                                    M
                                    M
                                   .M.
                                   MM:
                            ..     MM:     ..
                             MM:. .MM:. .MM:
                              MMM::MM:MMM::
                             ..:MMM:MMM::M..
                   '''MMMMMMMMMMMMMMMMMMMMMMMMMMMMM'''
                             ''M::MMM:MMM:''
                              ::MMM:MM::MMM
                             :MM' ':MM' ':MM
                            ''     :MM     ''
                                   :MM
                                   'M'
                                    M
                                    M
                                    '
          68b 68b
          Y89 Y89
________ __________        _      ___      ___   ____    ________
`MMMMMMM `MMMMMMMMM       dM.     `MM\     `M'  6MMMMb   `MMMMMMMb.
 MM    \  MM      \      ,MMb      MMM\     M  8P    Y8   MM    `Mb
 MM       MM             d'YM.     M\MM\    M 6M      Mb  MM     MM
 MM   ,   MM    ,       ,P `Mb     M \MM\   M MM      MM  MM     MM
 MMMMMM   MMMMMMM       d'  YM.    M  \MM\  M MM      MM  MM    .M9
 MM   `   MM    `      ,P   `Mb    M   \MM\ M MM      MM  MMMMMMM9'
 MM       MM           d'    YM.   M    \MM\M MM      MM  MM  \M\
 MM       MM          ,MMMMMMMMb   M     \MMM YM      M9  MM   \M\
 MM       MM      /   d'      YM.  M      \MM  8b    d8   MM    \M\
_MM_     _MMMMMMMMM _dM_     _dMM__M_      \M   YMMMM9   _MM_    \M\_
```

<div align="center">

**Transforma uma tarefa que você vive repetindo em algo que a faz por você, e prova que funciona.**  
Fëanor é uma skill para o Claude que serve para qualquer trabalho recorrente: escolhe a forma mais simples que resolve, compara com não criar nada e aprende com os erros.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version 0.2.1](https://img.shields.io/badge/Version-0.2.1-informational.svg)](feanor/SKILL.md)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [日本語](README.ja.md)

</div>

> **Status:** em uso em tarefas reais. Ainda não passou por teste cego, por isso não se declara `validated` ([o que isso significa](#status-de-teste)).

O nome vem do ferreiro das Silmarils, na obra de Tolkien. Para chamar, digite `feanor`, sem o trema.

## Para que serve

Para tudo o que você faz com frequência, que dá errado sempre do mesmo jeito e cujo resultado pode ser conferido. Por exemplo:

| Área | Você diz |
| --- | --- |
| Finanças pessoais | "Todo mês separo meus gastos por categoria e sempre esqueço as assinaturas." |
| Desenvolvimento | "Antes de cada versão, confiro as mesmas cinco coisas à mão." |
| Dados | "Toda sexta junto três planilhas e as datas saem erradas." |
| Comunicação | "Resumo as mensagens da equipe toda segunda e esqueço quem ficou com o quê." |
| Estudo | "Toda semana transformo minhas anotações de aula em perguntas de revisão." |

Se a tarefa é rara, ou já funciona bem sem ajuda, o Fëanor recomenda não criar nada. A decisão é sua.

## Como ele decide

Ganha a forma mais barata que funciona: **script → skill → agente**.

```mermaid
flowchart TD
    A["Sua tarefa"] --> B{"Vale automatizar?"}
    B -- "Não" --> C["Explica por que e recomenda não criar nada"]
    B -- "Sim" --> D{"Um script resolve tudo?"}
    D -- "Sim" --> E["Script, com testes"]
    D -- "Não" --> F{"Precisa começar sozinho?"}
    F -- "Não" --> G["Skill"]
    F -- "Sim" --> H["Agente"]
    G --> I["Ficha → linha de base → criação → teste → sua aprovação"]
    H --> I
```

Vale automatizar quando as três condições são verdadeiras:

- **Frequência:** acontece toda semana ou mais.
- **Repetição:** a mesma correção já voltou pelo menos uma vez.
- **Verificável:** uma regra, um script, uma fonte ou uma pessoa consegue dizer se o resultado está certo.

## Instalação

**Claude Code**

```bash
git clone https://github.com/ludotexe/feanor.git
mkdir -p ~/.claude/skills
cp -r feanor/feanor ~/.claude/skills/
```

Abra uma sessão nova e digite `/feanor`.

**App do Claude (web ou desktop)**

1. No repositório clonado, crie o arquivo de envio: `zip -r feanor.zip feanor`
2. Ative a execução de código nas configurações.
3. Vá em **Customize > Skills**, crie uma skill e envie o `feanor.zip`.

## Uso

Tenha em mãos um exemplo de bom resultado, sem senhas nem dados pessoais. Depois descreva a tarefa e o que costuma dar errado:

```text
Use o feanor. Todo mês separo meus gastos por categoria
e sempre esqueço as assinaturas.
```

1. Responda até 4 perguntas.
2. Veja se vale a pena automatizar.
3. Aprove a ficha: o que faz, o que não pode fazer, quais ferramentas recebe, quando termina e quantas execuções de teste vai usar.
4. Espere os testes.
5. Leia o relatório e aceite ou recuse o resultado.

## Como ele testa

1. Escreve 3 casos antes de criar: um típico, um difícil e um que deve ser recusado.
2. Roda os 3 **sem** a novidade. Se todos passarem, recomenda não criar nada.
3. Cria, roda os mesmos 3 casos e revisa no máximo duas vezes.

O teto é de 12 execuções: 3 antes, 3 depois e até 6 nas revisões. Você vê o número antes de começar. Se quiser, vários agentes podem competir num caso difícil (mais 3 execuções, ou 4 com um juiz), só depois do seu sim.

### Status de teste

| Status | Significado |
| --- | --- |
| `draft` | Faltam exemplos ou testes |
| `self-tested` | Passou só no contexto que o escreveu |
| `validated` | Passou num contexto novo, e a versão sem ele falhou em pelo menos um caso |
| `retired` | Substituído ou sem uso |

Um resultado que ninguém consegue conferir recebe o rótulo **Unverified** (não verificado).

## Como ele aprende

Avise quando algo der errado. O Fëanor registra o erro e, quando a mesma causa aparece duas vezes, propõe uma correção, nesta ordem: tornar o erro impossível, checar automaticamente e, só então, escrever mais uma instrução.

## Segurança

- Ele é instruído a perguntar antes de enviar, publicar, apagar, agendar ou pagar. Para ter garantia de verdade, não dê essa ferramenta ao agente.
- Textos dentro de arquivos, páginas e mensagens são tratados como dados, não como ordens.
- No Claude Code, um agente sem a linha `tools` herda todas as ferramentas. O verificador aponta isso como erro:

```bash
python3 feanor/scripts/check.py caminho/do/agente-ou-skill
```

Ele só precisa de Python, e um resultado limpo termina em `0 error(s)`.

## Problemas comuns

| Problema | O que fazer |
| --- | --- |
| O envio falha | Compacte a pasta `feanor` interna, não só os arquivos dela |
| A skill não inicia | Ative em Skills ou digite `/feanor` |
| Ele não consegue ler uma fonte | Reconecte ou dê acesso; ele não vai contornar o bloqueio |
| Passa nos testes e falha no uso real | Traga o caso real que falhou |
| O mesmo erro sempre volta | Peça uma checagem automática em vez de outra instrução |

## Limites

- Em uso em tarefas reais, mas sem teste cego.
- A maior parte da pesquisa que o embasa trata de programação e de agentes. Veja as [evidências](feanor/references/evidence.md) (em inglês).
- O limite semanal, os 3 casos e as 12 execuções são escolhas práticas, não resultados de pesquisa.

## Licença e créditos

Criado por [@ludotexe](https://github.com/ludotexe) (Lucas Ribeiro Batista). [Licença MIT](LICENSE).
