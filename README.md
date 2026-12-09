# Eleve · publicação automática no Instagram

Publica no Instagram (@e.levesi) os posts que foram **aprovados no Calendário Eleve**, todos os dias às **7h (Brasília)**.

- `fila/<CÓDIGO>/`: posts aprovados esperando o horário (`post.json` + `01.jpg`, `02.jpg`… ou um vídeo `.mp4` para Reels).
- `publicados/<CÓDIGO>/`: posts que já foram ao ar, com `resultado.json` (id e link).
- O GitHub Actions roda às 7h00 (reforços 7h30 e 8h00) e publica tudo que está aprovado e com horário vencido.
- Se algo falhar, a pasta ganha `erro.json` e o GitHub avisa por e-mail. Para tentar de novo, apague o `erro.json`.

## Fluxo
1. Mari/Gabriel aprovam o post no calendário (status **Aprovado**, com data; hora padrão 07:00).
2. A tarefa agendada "Eleve · Liberar posts aprovados" (todo dia às 6h30) baixa as imagens do calendário, roda `scripts/preparar.py` e `scripts/sincronizar.py` e dá push.
3. Às 7h o Actions publica via API do Instagram (Instagram Login, `graph.instagram.com`).
4. A tarefa de liberação do dia seguinte marca o post como `publicado` no calendário, com o link.

## Segredos (Settings → Secrets and variables → Actions)
- `IG_TOKEN`: token de longa duração do Instagram (obrigatório). Renovado toda segunda por `token.yml`.
- `GH_PAT`: token do GitHub que escreve segredos neste repositório (opcional; com ele o IG_TOKEN se renova sozinho).

As imagens ficam públicas neste repositório porque a API do Instagram exige URL pública.
