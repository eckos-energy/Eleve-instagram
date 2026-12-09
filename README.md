# Eleve · publicação automática no Instagram

Publica no Instagram (@e.levesi) os posts que foram **aprovados no Calendário Eleve**, no **dia e horário definidos em cada post** no calendário (padrão 07:00, horário de Brasília).

- `fila/<CÓDIGO>/`: posts aprovados esperando o horário (`post.json` + `01.jpg`, `02.jpg`… ou um vídeo `.mp4` para Reels).
- `publicados/<CÓDIGO>/`: posts que já foram ao ar, com `resultado.json` (id e link).
- O GitHub Actions confere a fila a cada 15 minutos e publica tudo que está aprovado e com data/hora vencida.
- Se algo falhar, a pasta ganha `erro.json` e o GitHub avisa por e-mail. Para tentar de novo, apague o `erro.json`.

## Fluxo
1. Mari/Gabriel aprovam o post no calendário (status **Aprovado**, com data; hora padrão 07:00).
2. A tarefa agendada "Eleve · Liberar posts aprovados" (todo dia às 6h30) baixa as imagens do calendário, roda `scripts/preparar.py` e `scripts/sincronizar.py` e dá push.
3. Às 7h o Actions publica via API do Instagram (`graph.facebook.com`, login unificado).
4. A tarefa de liberação do dia seguinte marca o post como `publicado` no calendário, com o link.

## Segredos (Settings → Secrets and variables → Actions)
- `IG_TOKEN`: token de usuário do sistema (Meta Business), que não expira.
- `IG_USER_ID`: id da conta do Instagram @e.levesi na API.

As imagens ficam públicas neste repositório porque a API do Instagram exige URL pública.
