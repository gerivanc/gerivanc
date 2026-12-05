# -*- coding: utf-8 -*-
"""Bilingual content (EN / PT-BR) of the legal pages of gerivan.me:
   privacy.html · terms.html · code-of-conduct.html
   Edit here and run:  python3 build_legal.py
   Strings may contain simple inline HTML (<strong>, <em>, <code>, <a>)."""

UPDATED = {"en": "December 4, 2026", "pt": "4 de dezembro de 2026"}
EFFECTIVE = {"en": "December 3, 2025", "pt": "3 de dezembro de 2025"}
EMAIL = '<a href="mailto:ask@gerivan.me">ask@gerivan.me</a>'
ISSUES = '<a href="https://github.com/gerivanc/gerivanc/issues" target="_blank" rel="noopener noreferrer">GitHub Issues</a>'
GH_GUIDE = "https://docs.github.com/en/site-policy/github-terms/github-community-guidelines#what-happens-if-someone-violates-githubs-policies"

UI = {
 "en": {"html_lang": "en", "skip": "Skip to content", "tag": "Legal", "toc": "Contents", "updated": "Last updated",
        "effective": "Effective date", "read": "min read", "lang_label": "Reading language", "lang_en": "English",
        "lang_pt": "Português", "theme": "Switch light / dark theme", "home": "Back to gerivan.me", "top": "Back to top",
        "related": "Related documents", "rights": "All rights reserved", "contact_h": "Get in touch",
        "contact_mail": "Email", "contact_issues": "Public questions", "nojs": "Your browser has JavaScript turned off, so both languages are shown: English first, then Portuguese."},
 "pt": {"html_lang": "pt-BR", "skip": "Pular para o conteúdo", "tag": "Jurídico", "toc": "Sumário", "updated": "Última atualização",
        "effective": "Data de vigência", "read": "min de leitura", "lang_label": "Idioma de leitura", "lang_en": "English",
        "lang_pt": "Português", "theme": "Alternar tema claro / escuro", "home": "Voltar ao gerivan.me", "top": "Voltar ao topo",
        "related": "Documentos relacionados", "rights": "Todos os direitos reservados", "contact_h": "Fale comigo",
        "contact_mail": "E-mail", "contact_issues": "Dúvidas públicas", "nojs": "O JavaScript do seu navegador está desligado, por isso os dois idiomas aparecem: primeiro inglês, depois português."},
}

def P(en, pt): return {"p": {"en": en, "pt": pt}}
def UL(en, pt): return {"ul": {"en": en, "pt": pt}}
def CONTACT(): return {"contact": True}

PAGES = [
# =================================================================== PRIVACY
{
 "id": "privacy", "file": "privacy.html", "icon": "🔒", "num": "01",
 "title": {"en": "Privacy Policy", "pt": "Política de Privacidade"},
 "lede": {"en": "How this website treats your information — in short: no forms, no cookies, no analytics scripts; only the public GitHub statistics images listed below.",
          "pt": "Como este site trata as suas informações — em resumo: sem formulários, sem cookies, sem scripts de analytics; apenas as imagens públicas de estatísticas do GitHub listadas abaixo."},
 "sections": [
  ("introduction", "📋", {"en": "Introduction", "pt": "Introdução"}, [
   P("Welcome to Gerivan Costa's portfolio website. This Privacy Policy explains how we collect, use, disclose and safeguard your information when you visit our website. Please read it carefully. If you do not agree with the terms of this Privacy Policy, please do not access the site.",
     "Bem-vindo ao site-portfólio de Gerivan Costa. Esta Política de Privacidade explica como coletamos, usamos, divulgamos e protegemos as suas informações quando você visita o nosso site. Leia-a com atenção. Se você não concordar com os termos desta Política de Privacidade, não acesse o site.")]),
  ("compliance-framework", "⚖️", {"en": "Compliance framework", "pt": "Marco de conformidade"}, [
   P("This website operates in full compliance with Brazilian and European data protection regulations, implementing all required principles and safeguards for user privacy.",
     "Este site opera em plena conformidade com as normas brasileiras e europeias de proteção de dados, aplicando todos os princípios e salvaguardas exigidos para a privacidade dos usuários.")]),
  ("lgpd", "🇧🇷", {"en": "Brazilian LGPD compliance", "pt": "Conformidade com a LGPD (Brasil)"}, [
   P("Our data processing follows the principles of the LGPD (Brazilian General Data Protection Law), including purpose limitation, data minimization, transparency, security and accountability. All data subjects have guaranteed rights under Brazilian law.",
     "O tratamento de dados segue os princípios da LGPD (Lei Geral de Proteção de Dados Pessoais), entre eles finalidade, necessidade (minimização de dados), transparência, segurança e responsabilização e prestação de contas. Todos os titulares de dados têm seus direitos garantidos pela legislação brasileira.")]),
  ("gdpr", "🇪🇺", {"en": "EU GDPR compliance", "pt": "Conformidade com o GDPR (União Europeia)"}, [
   P("For European Union visitors, we comply with GDPR requirements, including lawfulness, fairness, transparency, purpose limitation, data minimization, accuracy, storage limitation, integrity and confidentiality. Note that this site is hosted on GitHub Pages, operated by GitHub, Inc. (USA); any server log data referenced below may therefore be processed outside the EEA, subject to GitHub's own Data Protection Agreement and standard contractual clauses.",
     "Para visitantes da União Europeia, cumprimos os requisitos do GDPR (Regulamento Geral sobre a Proteção de Dados), incluindo licitude, lealdade, transparência, limitação da finalidade, minimização dos dados, exatidão, limitação da conservação, integridade e confidencialidade. Observe que este site é hospedado no GitHub Pages, operado pela GitHub, Inc. (EUA); por isso, eventuais registros de servidor mencionados abaixo podem ser tratados fora do Espaço Econômico Europeu, conforme o Acordo de Proteção de Dados do próprio GitHub e as cláusulas contratuais-padrão.")]),
  ("data-collection", "🔍", {"en": "Data collection", "pt": "Coleta de dados"}, [
   P("As a static website, we follow a privacy-by-design approach: there are no forms, no accounts, no cookies and no analytics scripts. GitHub Pages (the hosting provider) may collect standard server logs for security and maintenance.",
     "Por ser um site estático, adotamos a privacidade desde a concepção (privacy by design): não há formulários, contas, cookies nem scripts de analytics. O GitHub Pages (provedor de hospedagem) pode coletar registros-padrão de servidor para fins de segurança e manutenção."),
   {"h3": {"en": "Third-party services on the home page", "pt": "Serviços de terceiros na página inicial"}},
   P("To show that the projects are alive and maintained, the home page (<code>index.html</code> and <code>index-pt.html</code>) displays live statistics and status images. Your browser downloads them directly from the services below. Each request sends those services your IP address, your browser's user agent and, because of the strict referrer policy, only the origin <code>https://gerivan.me/</code> — never the page path, never cookies from this site. These are images only: the Content Security Policy prevents them from running any code here. The legal pages (privacy, terms, code of conduct) load none of them.",
     "Para mostrar que os projetos estão vivos e em manutenção, a página inicial (<code>index.html</code> e <code>index-pt.html</code>) exibe imagens de estatísticas e de status ao vivo. O seu navegador as baixa diretamente dos serviços abaixo. Cada requisição envia a esses serviços o seu endereço IP, a identificação do navegador (user agent) e, por causa da política de referência restrita, apenas a origem <code>https://gerivan.me/</code> — nunca o caminho da página, nunca cookies deste site. São apenas imagens: a Content Security Policy as impede de executar qualquer código aqui. As páginas jurídicas (privacidade, termos, código de conduta) não carregam nenhuma delas."),
   UL(["<strong>komarev.com</strong> — profile view counter of the GitHub account <em>gerivanc</em> (top bar). Each page view increments a public, anonymous counter; it is the only item that counts visits.",
       "<strong>img.shields.io</strong> — live status badges: CI results of the repositories, the PyPI version of EntroPy and the uptime/status of gerivan.me read from public JSON files. Fixed-label badges are served by gerivan.me itself.",
       "<strong>github-readme-activity-graph.vercel.app</strong> — contribution activity graph.",
       "<strong>streak-stats.demolab.com</strong> — contribution streak card.",
       "<strong>github-profile-summary-cards.vercel.app</strong> — profile summary, productive time and languages cards.",
       "<strong>api.github.com</strong> — the page script reads the public counters of the GitHub account (repositories, stars, followers). The answer is kept for 6 hours only in your own browser (localStorage)."],
      ["<strong>komarev.com</strong> — contador de visualizações do perfil da conta GitHub <em>gerivanc</em> (barra superior). Cada visualização da página incrementa um contador público e anônimo; é o único item que conta visitas.",
       "<strong>img.shields.io</strong> — selos de status ao vivo: resultado do CI dos repositórios, versão do EntroPy no PyPI e status/uptime do gerivan.me lidos de arquivos JSON públicos. Os selos de texto fixo são servidos pelo próprio gerivan.me.",
       "<strong>github-readme-activity-graph.vercel.app</strong> — gráfico de atividade de contribuições.",
       "<strong>streak-stats.demolab.com</strong> — cartão de sequência de contribuições.",
       "<strong>github-profile-summary-cards.vercel.app</strong> — cartões de resumo do perfil, horário produtivo e linguagens.",
       "<strong>api.github.com</strong> — o script da página lê os contadores públicos da conta GitHub (repositórios, estrelas, seguidores). A resposta fica guardada por 6 horas apenas no seu próprio navegador (localStorage)."]),
   P("Purpose and legal basis: showing public, aggregated information about the author's open-source work, on the basis of legitimate interest (LGPD art. 7, IX; GDPR art. 6(1)(f)). Gerivan Costa does not receive, store or combine any data from these requests. Each service processes them under its own privacy policy. You can avoid every one of them by blocking third-party images in your browser — the site keeps working and shows the statistics saved at build time.",
     "Finalidade e base legal: exibir informações públicas e agregadas sobre o trabalho de código aberto do autor, com base no legítimo interesse (LGPD art. 7º, IX; GDPR art. 6º, 1, f). Gerivan Costa não recebe, não armazena e não cruza nenhum dado dessas requisições. Cada serviço as trata conforme a sua própria política de privacidade. Você pode evitar todas elas bloqueando imagens de terceiros no navegador — o site continua funcionando e mostra as estatísticas salvas no momento da publicação.")]),
  ("data-security", "🔐", {"en": "Data security", "pt": "Segurança dos dados"}, [
   P("Security measures on this page include HTTPS encryption, a strict Content Security Policy that blocks third-party scripts, inline code and embedded frames, MIME type validation and a strict referrer policy. The only scripts on this page are small first-party files that switch the reading language (EN/PT) and the light/dark theme and register an offline cache (service worker) for the site's own files; your choices are stored only in your own browser (localStorage) and are never sent to any server. No external tracking or analytics scripts are loaded on any page.",
     "As medidas de segurança desta página incluem criptografia HTTPS, uma Content Security Policy rígida que bloqueia scripts de terceiros, código inline e quadros incorporados, validação do tipo MIME e uma política de referência (referrer) restrita. Os únicos scripts desta página são pequenos arquivos próprios que alternam o idioma de leitura (EN/PT) e o tema claro/escuro e registram um cache offline (service worker) para os arquivos do próprio site; as suas escolhas ficam guardadas apenas no seu próprio navegador (localStorage) e nunca são enviadas a nenhum servidor. Nenhum script externo de rastreamento ou de analytics é carregado em nenhuma página.")]),
  ("data-retention", "📁", {"en": "Data retention", "pt": "Retenção de dados"}, [
   P("Since no personal data is collected by the author, no retention periods apply on our side. Server logs kept by GitHub Pages, and any data handled by the third-party services listed under “Data collection”, follow the privacy policy and retention practices of each provider. Preferences and cached files stored in your browser stay there until you clear them.",
     "Como o autor não coleta dados pessoais, não se aplicam prazos de retenção da nossa parte. Os registros de servidor mantidos pelo GitHub Pages e os dados eventualmente tratados pelos serviços de terceiros listados em “Coleta de dados” seguem a política de privacidade e as práticas de retenção de cada provedor. As preferências e os arquivos em cache guardados no seu navegador permanecem nele até você apagá-los.")]),
  ("your-rights", "👤", {"en": "Your rights", "pt": "Seus direitos"}, [
   P("Under both the LGPD and the GDPR, you have comprehensive rights regarding your personal data. These include access, rectification, deletion, restriction of processing, data portability, objection to processing and protection against automated decision-making.",
     "Tanto pela LGPD quanto pelo GDPR, você tem amplos direitos sobre os seus dados pessoais. Entre eles: acesso, correção, eliminação, restrição do tratamento, portabilidade, oposição ao tratamento e proteção contra decisões automatizadas.")]),
  ("children", "👶", {"en": "Children's privacy", "pt": "Privacidade de crianças"}, [
   P("This website is not directed to children under 13 (United States) or 16 (European Union). We do not knowingly collect information from children. The content is technical and intended for professional audiences.",
     "Este site não é direcionado a crianças menores de 13 anos (Estados Unidos) ou de 16 anos (União Europeia). Não coletamos intencionalmente informações de crianças. O conteúdo é técnico e voltado a um público profissional.")]),
  ("policy-changes", "🔄", {"en": "Policy changes", "pt": "Alterações desta política"}, [
   P("We may update this Privacy Policy periodically to reflect changes in our practices or legal requirements. The updated version takes effect immediately upon posting, and the “Last updated” date indicates the most recent revision.",
     "Podemos atualizar esta Política de Privacidade periodicamente para refletir mudanças nas nossas práticas ou em exigências legais. A versão atualizada entra em vigor assim que for publicada, e a data de “Última atualização” indica a revisão mais recente.")]),
  ("important-notice", "⚠️", {"en": "Important notice", "pt": "Aviso importante"}, [
   P("This is a static portfolio website. We do not collect personal data through forms, cookies or analytics tools. The only requests to other services are the public statistics images and the GitHub API call described in “Data collection”, and GitHub Pages may collect basic server logs as outlined in its privacy policy.",
     "Este é um site-portfólio estático. Não coletamos dados pessoais por meio de formulários, cookies ou ferramentas de analytics. As únicas requisições a outros serviços são as imagens públicas de estatísticas e a consulta à API do GitHub descritas em “Coleta de dados”, e o GitHub Pages pode coletar registros básicos de servidor, conforme descrito em sua política de privacidade.")]),
  ("contact-information", "📧", {"en": "Contact information", "pt": "Informações de contato"}, [
   P(f"For any questions about this Privacy Policy, data protection inquiries, or to exercise your rights under the LGPD/GDPR, please email {EMAIL}. We aim to respond within 7 business days.",
     f"Para dúvidas sobre esta Política de Privacidade, solicitações sobre proteção de dados ou para exercer os seus direitos previstos na LGPD/GDPR, escreva para {EMAIL}. Procuramos responder em até 7 dias úteis."),
   CONTACT()]),
 ]},
# =================================================================== TERMS
{
 "id": "terms", "file": "terms.html", "icon": "⚖️", "num": "02",
 "title": {"en": "Terms of Use", "pt": "Termos de Uso"},
 "lede": {"en": "The rules for using this portfolio website and the projects it showcases.",
          "pt": "As regras de uso deste site-portfólio e dos projetos que ele apresenta."},
 "sections": [
  ("acceptance-of-terms", "📋", {"en": "Acceptance of terms", "pt": "Aceitação dos termos"}, [
   P("By accessing and using Gerivan Costa's portfolio website (“the Website”), you accept and agree to be bound by these Terms of Use. If you do not agree to these terms, please do not use the Website.",
     "Ao acessar e usar o site-portfólio de Gerivan Costa (“o Site”), você aceita estes Termos de Uso e concorda em cumpri-los. Se não concordar com estes termos, não utilize o Site.")]),
  ("legal-framework", "⚖️", {"en": "Legal framework", "pt": "Marco legal"}, [
   P("These Terms operate under the Brazilian legal framework while maintaining compliance with European Union regulations for international visitors.",
     "Estes Termos seguem o ordenamento jurídico brasileiro e mantêm a conformidade com as normas da União Europeia para visitantes internacionais.")]),
  ("brazilian-law-compliance", "🇧🇷", {"en": "Brazilian law compliance", "pt": "Conformidade com a legislação brasileira"}, [
   P("Full compliance with Brazilian legislation, including data protection (LGPD), internet regulations (Marco Civil da Internet), consumer rights and software intellectual property laws.",
     "Plena conformidade com a legislação brasileira, incluindo proteção de dados (LGPD), regulação da internet (Marco Civil da Internet), direitos do consumidor e leis de propriedade intelectual de software.")]),
  ("european-union-compliance", "🇪🇺", {"en": "European Union compliance", "pt": "Conformidade com a União Europeia"}, [
   P("For EU visitors, these Terms comply with the General Data Protection Regulation, the ePrivacy Directive for electronic communications and the Unfair Commercial Practices Directive.",
     "Para visitantes da União Europeia, estes Termos estão em conformidade com o Regulamento Geral sobre a Proteção de Dados (GDPR), a Diretiva ePrivacy sobre comunicações eletrônicas e a Diretiva sobre Práticas Comerciais Desleais.")]),
  ("intellectual-property", "📄", {"en": "Intellectual property", "pt": "Propriedade intelectual"}, [
   P("All website content is the intellectual property of Gerivan Costa unless otherwise stated. Open-source projects follow their specified licenses. Users receive limited viewing rights only.",
     "Todo o conteúdo do site é propriedade intelectual de Gerivan Costa, salvo indicação em contrário. Os projetos de código aberto seguem as licenças indicadas em cada um. Os usuários recebem apenas direitos limitados de visualização.")]),
  ("prohibited-activities", "🚫", {"en": "Prohibited activities", "pt": "Atividades proibidas"}, [
   P("Users may not:", "Os usuários não podem:"),
   UL(["reverse engineer components;", "use automated access systems;", "attempt unauthorized access;", "use the Website for illegal purposes;", "create derivative works without permission;", "infringe the rights of others."],
      ["fazer engenharia reversa de componentes;", "usar sistemas de acesso automatizado;", "tentar acesso não autorizado;", "usar o Site para fins ilegais;", "criar obras derivadas sem permissão;", "violar direitos de terceiros."])]),
  ("external-links", "🔗", {"en": "External links", "pt": "Links externos"}, [
   P("External links are provided for convenience only. We do not control, endorse or assume responsibility for third-party websites. All external links include security attributes for user protection.",
     "Os links externos são fornecidos apenas por conveniência. Não controlamos, não endossamos e não assumimos responsabilidade por sites de terceiros. Todos os links externos incluem atributos de segurança para proteger o usuário.")]),
  ("disclaimer-of-warranties", "📊", {"en": "Disclaimer of warranties", "pt": "Isenção de garantias"}, [
   P("The Website is provided without warranties of any kind. No guarantees are made regarding accuracy, uninterrupted operation, freedom from harmful components, or results from demonstrated technologies.",
     "O Site é fornecido sem garantias de qualquer natureza. Não há garantia quanto à exatidão, ao funcionamento ininterrupto, à ausência de componentes nocivos ou aos resultados das tecnologias demonstradas.")]),
  ("limitation-of-liability", "⚖️", {"en": "Limitation of liability", "pt": "Limitação de responsabilidade"}, [
   P("To the fullest extent permitted by law, Gerivan Costa dos Santos shall not be liable for direct, indirect, incidental or consequential damages, loss of profits or data, security incidents arising from user actions, or third-party service issues.",
     "Na máxima extensão permitida por lei, Gerivan Costa dos Santos não será responsável por danos diretos, indiretos, incidentais ou consequentes, lucros cessantes ou perda de dados, incidentes de segurança decorrentes de ações do usuário ou falhas de serviços de terceiros.")]),
  ("jurisdiction-and-governing-law", "🌍", {"en": "Jurisdiction and governing law", "pt": "Jurisdição e legislação aplicável"}, [
   P("These Terms are governed by Brazilian law. Disputes are resolved through negotiation, then mediation in Brazil, and finally through the competent Brazilian courts. EU users retain their local consumer protection rights.",
     "Estes Termos são regidos pela legislação brasileira. As controvérsias são resolvidas primeiro por negociação, depois por mediação no Brasil e, por fim, pelo foro brasileiro competente. Usuários da União Europeia mantêm os direitos de proteção ao consumidor do seu país.")]),
  ("changes-to-terms", "🔄", {"en": "Changes to terms", "pt": "Alterações dos termos"}, [
   P("We reserve the right to modify these Terms at any time. Changes take effect immediately upon posting. Continued use of the Website constitutes acceptance of the modified Terms.",
     "Reservamo-nos o direito de alterar estes Termos a qualquer momento. As alterações entram em vigor assim que publicadas. O uso continuado do Site significa a aceitação dos Termos alterados.")]),
  ("security-implementation", "🛡️", {"en": "Security implementation", "pt": "Implementação de segurança"}, [
   P("Security headers are declared for this page. The Content Security Policy is enforced by the browser and restricts resource loading and script execution. MIME validation and referrer policy are also active. Note that X-Frame-Options only takes effect when sent as an HTTP response header rather than a <code>&lt;meta&gt;</code> tag; on static hosting without custom headers, full clickjacking protection depends on the hosting/CDN layer.",
     "Esta página declara cabeçalhos de segurança. A Content Security Policy é aplicada pelo navegador e restringe o carregamento de recursos e a execução de scripts. A validação de MIME e a política de referência (referrer) também estão ativas. Observe que o X-Frame-Options só tem efeito quando enviado como cabeçalho de resposta HTTP, e não como tag <code>&lt;meta&gt;</code>; em hospedagem estática sem cabeçalhos personalizados, a proteção completa contra clickjacking depende da camada de hospedagem/CDN.")]),
  ("security-notice", "🔒", {"en": "Security notice", "pt": "Aviso de segurança"}, [
   P("This Website implements advanced security measures. Attempting to bypass security features — including CSP bypass, XSS attacks, clickjacking or code injection — is strictly prohibited and may result in legal action.",
     "Este Site adota medidas de segurança avançadas. Tentar burlar os recursos de segurança — incluindo contornar a CSP, ataques XSS, clickjacking ou injeção de código — é estritamente proibido e pode resultar em medidas judiciais.")]),
  ("disclaimer", "⚠️", {"en": "Disclaimer", "pt": "Aviso legal"}, [
   P("This is a personal portfolio website showcasing projects and skills. All information is provided “as is”, without warranties of any kind. The content represents technical demonstrations and should not be considered professional advice.",
     "Este é um site-portfólio pessoal que apresenta projetos e habilidades. Todas as informações são fornecidas “no estado em que se encontram”, sem garantias de qualquer natureza. O conteúdo representa demonstrações técnicas e não deve ser considerado aconselhamento profissional.")]),
  ("contact-information", "📧", {"en": "Contact information", "pt": "Informações de contato"}, [
   P(f"For questions about these Terms of Use, please email {EMAIL}. We aim to respond to all legitimate inquiries within 7 business days.",
     f"Para dúvidas sobre estes Termos de Uso, escreva para {EMAIL}. Procuramos responder a todas as solicitações legítimas em até 7 dias úteis."),
   CONTACT()]),
 ]},
# =================================================================== CODE OF CONDUCT
{
 "id": "code-of-conduct", "file": "code-of-conduct.html", "icon": "🤝", "num": "03",
 "title": {"en": "Code of Conduct", "pt": "Código de Conduta"},
 "lede": {"en": "How we keep the portfolio and its repositories a welcoming, respectful and professional space.",
          "pt": "Como mantemos o portfólio e seus repositórios um espaço acolhedor, respeitoso e profissional."},
 "sections": [
  ("pledge", "🤝", {"en": "Our pledge", "pt": "Nosso compromisso"}, [
   P("In the interest of fostering an open and welcoming environment, I pledge to make participation in discussions about my portfolio and projects a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.",
     "Para promover um ambiente aberto e acolhedor, comprometo-me a fazer da participação nas discussões sobre o meu portfólio e os meus projetos uma experiência livre de assédio para todas as pessoas, independentemente de idade, tamanho corporal, deficiência, etnia, identidade e expressão de gênero, nível de experiência, nacionalidade, aparência pessoal, raça, religião, ou identidade e orientação sexual.")]),
  ("scope", "🌐", {"en": "Scope", "pt": "Abrangência"}, [
   P("This Code of Conduct applies within all portfolio spaces, including:", "Este Código de Conduta se aplica a todos os espaços do portfólio, incluindo:"),
   UL(["GitHub Issues and Discussions on the repository", "Comments on portfolio website content", "Any communication regarding portfolio content", "Social media interactions about my work", "Email correspondence related to portfolio matters"],
      ["Issues e Discussions do GitHub no repositório", "Comentários sobre o conteúdo do site-portfólio", "Qualquer comunicação sobre o conteúdo do portfólio", "Interações em redes sociais sobre o meu trabalho", "Correspondência por e-mail relacionada ao portfólio"]),
   P("It also applies when an individual is representing the portfolio or its community in public spaces, such as conferences, meetups or online platforms.",
     "Também se aplica quando uma pessoa representa o portfólio ou a sua comunidade em espaços públicos, como conferências, encontros ou plataformas on-line.")]),
  ("standards", "✅", {"en": "Encouraged behavior", "pt": "Comportamentos incentivados"}, [
   P("Examples of behavior that contributes to creating a positive environment include:", "Exemplos de comportamentos que ajudam a criar um ambiente positivo:"),
   UL(["<strong>Respectful dialogue:</strong> using welcoming and inclusive language", "<strong>Constructive feedback:</strong> providing helpful, specific suggestions", "<strong>Professional courtesy:</strong> being considerate of different viewpoints and experiences", "<strong>Graceful acceptance:</strong> accepting constructive criticism gracefully", "<strong>Focus on content:</strong> keeping discussions relevant to portfolio content and projects", "<strong>Empathy:</strong> showing empathy towards other community members"],
      ["<strong>Diálogo respeitoso:</strong> usar linguagem acolhedora e inclusiva", "<strong>Feedback construtivo:</strong> oferecer sugestões úteis e específicas", "<strong>Cortesia profissional:</strong> considerar pontos de vista e experiências diferentes", "<strong>Aceitação serena:</strong> receber críticas construtivas com elegância", "<strong>Foco no conteúdo:</strong> manter as discussões relacionadas ao conteúdo e aos projetos do portfólio", "<strong>Empatia:</strong> demonstrar empatia com os demais membros da comunidade"])]),
  ("unacceptable", "❌", {"en": "Unacceptable behavior", "pt": "Comportamentos inaceitáveis"}, [
   UL(["<strong>Disrespectful comments:</strong> trolling, insulting or derogatory comments, and personal or political attacks", "<strong>Harassment:</strong> public or private harassment of any kind", "<strong>Inappropriate content:</strong> publishing others' private information without explicit permission", "<strong>Discrimination:</strong> any conduct which could reasonably be considered inappropriate in a professional setting", "<strong>Spam:</strong> unsolicited promotional content or irrelevant links", "<strong>Misinformation:</strong> deliberate spreading of false information"],
      ["<strong>Comentários desrespeitosos:</strong> provocações (trolling), comentários ofensivos ou depreciativos e ataques pessoais ou políticos", "<strong>Assédio:</strong> assédio público ou privado de qualquer tipo", "<strong>Conteúdo inadequado:</strong> publicar informações privadas de terceiros sem permissão explícita", "<strong>Discriminação:</strong> qualquer conduta que possa ser razoavelmente considerada inadequada em um ambiente profissional", "<strong>Spam:</strong> conteúdo promocional não solicitado ou links irrelevantes", "<strong>Desinformação:</strong> espalhar deliberadamente informações falsas"])]),
  ("responsibilities", "🧑‍💻", {"en": "Responsibilities", "pt": "Responsabilidades"}, [
   P("As the portfolio maintainer, I am responsible for:", "Como mantenedor do portfólio, sou responsável por:"),
   UL(["Clarifying the standards of acceptable behavior", "Taking appropriate and fair corrective action in response to any instances of unacceptable behavior", "Ensuring consistent enforcement of this Code of Conduct", "Maintaining a welcoming environment for all contributors and visitors"],
      ["Esclarecer os padrões de comportamento aceitável", "Tomar medidas corretivas adequadas e justas diante de qualquer comportamento inaceitável", "Garantir a aplicação consistente deste Código de Conduta", "Manter um ambiente acolhedor para todos os colaboradores e visitantes"])]),
  ("reporting", "📣", {"en": "Reporting guidelines", "pt": "Como fazer uma denúncia"}, [
   P(f"If you experience or witness unacceptable behavior, or have any other concerns, please report it to {EMAIL}. When reporting, please include:",
     f"Se você sofrer ou presenciar um comportamento inaceitável, ou tiver qualquer outra preocupação, informe pelo e-mail {EMAIL}. Na denúncia, inclua:"),
   UL(["Your contact information", "A clear description of what happened", "When and where the incident occurred", "Any relevant context or screenshots", "Names (real, nicknames or pseudonyms) of any individuals involved", "Other people who witnessed the incident"],
      ["Seus dados de contato", "Uma descrição clara do que aconteceu", "Quando e onde o incidente ocorreu", "Qualquer contexto relevante ou capturas de tela", "Nomes (reais, apelidos ou pseudônimos) das pessoas envolvidas", "Outras pessoas que presenciaram o incidente"]),
   P("All reports will be kept confidential.", "Todas as denúncias serão mantidas em sigilo.")]),
  ("enforcement", "⚖️", {"en": "Enforcement process", "pt": "Processo de aplicação"}, [
   {"steps": [
     {"t": {"en": "Review", "pt": "Análise"},
      "ul": {"en": ["All reports will be reviewed and investigated promptly", "Confidentiality will be maintained throughout the investigation"],
             "pt": ["Todas as denúncias serão analisadas e investigadas prontamente", "O sigilo será mantido durante toda a investigação"]}},
     {"t": {"en": "Response", "pt": "Resposta"},
      "p": {"en": "If a participant engages in unacceptable behavior, I may take any action deemed appropriate, including:",
            "pt": "Se um participante adotar um comportamento inaceitável, posso tomar a medida que considerar adequada, incluindo:"},
      "ul": {"en": ["A private warning", "Temporary restriction from participation", "Permanent ban from portfolio spaces", "Reporting to appropriate authorities if necessary"],
             "pt": ["Uma advertência privada", "Restrição temporária de participação", "Banimento permanente dos espaços do portfólio", "Comunicação às autoridades competentes, se necessário"]}},
     {"t": {"en": "Appeals", "pt": "Recursos"},
      "ul": {"en": [f"Participants may appeal enforcement decisions by emailing {EMAIL}", "Appeals will be reviewed within 7 business days"],
             "pt": [f"Os participantes podem recorrer das decisões pelo e-mail {EMAIL}", "Os recursos serão analisados em até 7 dias úteis"]}},
   ]}]),
  ("grievances", "📝", {"en": "Addressing grievances", "pt": "Contestações"}, [
   P("If you feel you have been falsely or unfairly accused of violating this Code of Conduct, you should notify me with a concise description of your grievance. Your grievance will be handled in accordance with our existing governing policies.",
     "Se você entender que foi acusado de forma falsa ou injusta de violar este Código de Conduta, envie-me uma descrição objetiva da sua contestação. Ela será tratada de acordo com as nossas políticas vigentes.")]),
  ("good-faith", "🕊️", {"en": "Good faith", "pt": "Boa-fé"}, [
   P("All participants in portfolio spaces are expected to act in good faith when:", "Espera-se que todos os participantes dos espaços do portfólio ajam de boa-fé ao:"),
   UL(["Reporting violations of this Code of Conduct", "Participating in investigations", "Enforcing this Code of Conduct"],
      ["Denunciar violações deste Código de Conduta", "Participar de investigações", "Aplicar este Código de Conduta"]),
   P("Deliberate false reporting or abuse of the reporting system is itself a violation of this Code of Conduct.",
     "Fazer denúncias falsas de forma deliberada ou abusar do canal de denúncias é, por si só, uma violação deste Código de Conduta.")]),
  ("privacy", "🔐", {"en": "Privacy and confidentiality", "pt": "Privacidade e sigilo"}, [
   UL(["All communication related to Code of Conduct violations will be treated confidentially", "Personal information will only be shared with those involved in investigating and resolving the incident", "Public statements about enforcement actions will protect the privacy of victims"],
      ["Toda comunicação relacionada a violações do Código de Conduta será tratada com sigilo", "Informações pessoais só serão compartilhadas com quem participa da investigação e da solução do incidente", "Declarações públicas sobre as medidas aplicadas protegerão a privacidade das vítimas"]),
   P('See also the <a href="/privacy.html">Privacy Policy</a>.', 'Veja também a <a href="/privacy.html">Política de Privacidade</a>.')]),
  ("community", "🧭", {"en": "Community guidelines", "pt": "Diretrizes da comunidade"}, [
   {"callout": {"kind": "info", "t": {"en": "Contributions are welcome", "pt": "Contribuições são bem-vindas"},
     "html": {"en": f"<strong>No permission is needed.</strong> Anyone can open an Issue, fork the repository, create a branch, commit and submit a Pull Request — the MIT License and GitHub's terms allow it. For larger changes, opening an Issue first to talk about the idea helps avoid duplicated work. Questions are welcome at {EMAIL} or in the {ISSUES}.",
              "pt": f"<strong>Não é preciso pedir permissão.</strong> Qualquer pessoa pode abrir uma Issue, fazer fork do repositório, criar uma branch, fazer commits e enviar um Pull Request — a Licença MIT e os termos do GitHub permitem. Para mudanças maiores, abrir antes uma Issue para conversar sobre a ideia ajuda a evitar trabalho duplicado. Dúvidas são bem-vindas pelo e-mail {EMAIL} ou nas {ISSUES}."}}},
   P("Talking about plans early makes our community of contributors and code creators stronger and more harmonious, a place where everyone feels welcome and has a real sense of belonging. It lets us coordinate efforts, avoid duplicated work and give every contribution the attention it deserves.",
     "Conversar cedo sobre os planos torna a nossa comunidade de colaboradores e criadores de código mais forte e harmoniosa, um lugar onde todos se sentem bem-vindos e com verdadeiro senso de pertencimento. Isso permite coordenar esforços, evitar trabalho duplicado e dar a cada contribuição a atenção que ela merece."),
   {"callout": {"kind": "warn", "t": {"en": "Warning", "pt": "Atenção"},
     "html": {"en": f"<strong>Any unfriendly conduct, including disrespect toward the repository creator, will be reported to GitHub</strong>, which will take all appropriate actions within its authority under its content and user policies (<a href=\"{GH_GUIDE}\" target=\"_blank\" rel=\"noopener noreferrer\">GitHub Community Guidelines</a>).",
              "pt": f"<strong>Qualquer conduta hostil, incluindo desrespeito ao criador do repositório, será denunciada ao GitHub</strong>, que tomará todas as medidas cabíveis dentro de sua competência, conforme suas políticas de conteúdo e de usuários (<a href=\"{GH_GUIDE}\" target=\"_blank\" rel=\"noopener noreferrer\">Diretrizes da Comunidade do GitHub</a>)."}}},
   {"h3": {"en": "How to contribute, step by step", "pt": "Como contribuir, passo a passo"}},
   {"steps": [
     {"t": {"en": "Fork the repository", "pt": "Faça um fork do repositório"},
      "p": {"en": "<strong>Create a copy in your account.</strong> Go to the original repository on GitHub and click the <strong>Fork</strong> button in the upper-right corner. This creates an exact copy of the project in your own profile.",
            "pt": "<strong>Crie uma cópia na sua conta.</strong> Acesse o repositório original no GitHub e clique no botão <strong>Fork</strong>, no canto superior direito. Isso cria uma cópia exata do projeto no seu próprio perfil."}},
     {"t": {"en": "Clone and create a branch", "pt": "Clone e crie uma branch"},
      "p": {"en": "<strong>Work in isolation.</strong> Clone the repository from your account to your machine (<code>git clone ...</code>). Then create a new branch for your change:",
            "pt": "<strong>Trabalhe de forma isolada.</strong> Clone o repositório da sua conta para a sua máquina (<code>git clone ...</code>). Depois, crie uma nova branch para a sua alteração:"},
      "code": "git checkout -b my-fix"},
     {"t": {"en": "Make your changes and commit", "pt": "Faça as alterações e o commit"},
      "p": {"en": "<strong>Document clearly what changed.</strong> Make the necessary changes to the code or documentation, test locally, and commit with clear messages:",
            "pt": "<strong>Documente com clareza o que mudou.</strong> Faça as alterações necessárias no código ou na documentação, teste localmente e faça o commit com mensagens claras:"},
      "code": 'git commit -m "docs: fix broken link in README"'},
     {"t": {"en": "Push and open a Pull Request", "pt": "Envie e abra um Pull Request"},
      "p": {"en": "<strong>Share your work.</strong> Push the branch to your fork and open a Pull Request against <code>main</code>, explaining what changed and why. Every contribution is reviewed with care.",
            "pt": "<strong>Compartilhe o seu trabalho.</strong> Envie a branch para o seu fork e abra um Pull Request para a <code>main</code>, explicando o que mudou e por quê. Toda contribuição é revisada com atenção."},
      "code": "git push origin my-fix"},
   ]},
   P(f'📌 <strong>Reference:</strong> <a href="{GH_GUIDE}" target="_blank" rel="noopener noreferrer">GitHub Community Guidelines</a>',
     f'📌 <strong>Referência:</strong> <a href="{GH_GUIDE}" target="_blank" rel="noopener noreferrer">Diretrizes da Comunidade do GitHub</a>')]),
  ("values", "🌟", {"en": "Our community values", "pt": "Nossos valores"}, [
   {"values": [
     ({"en": "Collaboration over competition", "pt": "Colaboração acima da competição"},
      {"en": "We believe in working together to improve and learn, rather than competing for attention or recognition.", "pt": "Acreditamos em trabalhar juntos para melhorar e aprender, em vez de competir por atenção ou reconhecimento."}),
     ({"en": "Learning over knowing", "pt": "Aprender acima de saber"},
      {"en": "We value the process of learning and growth more than appearing to already know everything.", "pt": "Valorizamos o processo de aprendizado e crescimento mais do que parecer que já sabemos tudo."}),
     ({"en": "Substance over style", "pt": "Conteúdo acima da aparência"},
      {"en": "While presentation matters, we prioritize meaningful content and genuine contributions over superficial appearances.", "pt": "A apresentação importa, mas priorizamos conteúdo relevante e contribuições genuínas em vez de aparências superficiais."}),
     ({"en": "Inclusion over exclusion", "pt": "Inclusão acima da exclusão"},
      {"en": "We actively work to include diverse perspectives and make our community accessible to everyone.", "pt": "Trabalhamos ativamente para incluir perspectivas diversas e tornar a nossa comunidade acessível a todos."}),
   ]},
   {"h3": {"en": "🎯 Expected outcomes", "pt": "🎯 Resultados esperados"}},
   P("By following this Code of Conduct, we aim to create an environment where:", "Ao seguir este Código de Conduta, buscamos criar um ambiente em que:"),
   UL(["Everyone feels safe to participate and contribute", "Discussions are productive and respectful", "Feedback leads to genuine improvement", "The portfolio accurately represents quality work and professional standards"],
      ["Todos se sintam seguros para participar e contribuir", "As discussões sejam produtivas e respeitosas", "O feedback leve a melhorias reais", "O portfólio represente com fidelidade um trabalho de qualidade e padrões profissionais"])]),
  ("attribution", "📖", {"en": "Attribution", "pt": "Atribuição"}, [
   P("This Code of Conduct is adapted from:", "Este Código de Conduta foi adaptado de:"),
   UL(['<a href="https://www.contributor-covenant.org" target="_blank" rel="noopener noreferrer">Contributor Covenant</a>, version 2.1', '<a href="http://citizencodeofconduct.org/" target="_blank" rel="noopener noreferrer">Citizen Code of Conduct</a>', '<a href="https://www.djangoproject.com/conduct/" target="_blank" rel="noopener noreferrer">Django Code of Conduct</a>'],
      ['<a href="https://www.contributor-covenant.org" target="_blank" rel="noopener noreferrer">Contributor Covenant</a>, versão 2.1', '<a href="http://citizencodeofconduct.org/" target="_blank" rel="noopener noreferrer">Citizen Code of Conduct</a>', '<a href="https://www.djangoproject.com/conduct/" target="_blank" rel="noopener noreferrer">Código de Conduta do Django</a>'])]),
  ("modifications", "🔄", {"en": "Modifications", "pt": "Alterações"}, [
   P("This Code of Conduct may be revised at any time by the portfolio maintainer. When changes are made, they will be announced in the repository and the revision date will be updated.",
     "Este Código de Conduta pode ser revisado a qualquer momento pelo mantenedor do portfólio. Quando houver mudanças, elas serão anunciadas no repositório e a data de revisão será atualizada.")]),
  ("contact", "❓", {"en": "Questions?", "pt": "Dúvidas?"}, [
   P(f"If you have questions about this Code of Conduct, please email {EMAIL} or open a topic in {ISSUES}.",
     f"Se tiver dúvidas sobre este Código de Conduta, escreva para {EMAIL} ou abra um tópico no {ISSUES}."),
   CONTACT(),
   P("<strong>Thank you for helping make this a welcoming, professional space for everyone! ✨</strong>",
     "<strong>Obrigado por ajudar a fazer deste um espaço acolhedor e profissional para todos! ✨</strong>")]),
 ]},
]
