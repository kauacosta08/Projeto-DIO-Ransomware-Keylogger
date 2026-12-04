# Projeto-DIO-Ransomware-Keylogger

Simulação Prática de Malware em Ambiente Controlado (Ransomware e Keylogger)

Este repositório reúne dois projetos práticos desenvolvidos durante o bootcamp da DIO em parceria com o Santander, focados na compreensão do funcionamento interno de malwares para fins estritamente educacionais e defensivos.

O que eu aprendi
Na prática, ficou muito claro como ameaças reais exploram funções comuns do próprio sistema operacional, como leitura e escrita de arquivos, navegação entre diretórios e monitoramento de eventos de teclado, para agir de forma silenciosa. Além da lógica de programação, aprendi como funciona a criptografia simétrica na prática, passando pela geração de chave, cifragem e decifragem de arquivos locais. Também entendi como capturar e filtrar eventos de teclado em tempo real sem travar a aplicação principal, utilizando listeners e threads paralelas para o envio automatizado de dados, além da importância de isolar testes em pastas específicas e nunca expor chaves criptográficas ou credenciais de acesso em repositórios públicos.

Ferramentas usadas
Para construir os dois projetos, utilizei o Python 3 como linguagem base para os scripts de automação e manipulação do sistema, dentro do VS Code e com o GitHub para versionamento e entrega. No projeto de Ransomware, usei a biblioteca Cryptography (com o módulo Fernet) para gerar chaves simétricas seguras e criptografar ou descriptografar os arquivos de teste, junto com a biblioteca nativa OS para mapear diretórios e percorrer arquivos de forma recursiva. Já no Keylogger, utilizei a biblioteca Pynput (módulo keyboard) para interceptar as teclas pressionadas, o Smtplib e o Email (MIMEText) para autenticar via SMTP e automatizar o envio dos logs por e-mail, e o Threading (Timer) para agendar os disparos periódicos em segundo plano sem interromper a captura.

Diferença do keylogger para o ransomware
Embora ambos sejam classificados como malwares, eles têm objetivos e comportamentos completamente opostos. O ransomware age de forma destrutiva e visível, bloqueando o acesso do usuário aos próprios arquivos por meio de criptografia forte e exigindo um resgate (geralmente em criptomoedas) em troca da chave de descriptografia, com o foco em paralisar operações e forçar um pagamento imediato. Já o keylogger age de forma furtiva, tentando passar despercebido pelo máximo de tempo possível. Ele não altera nem bloqueia arquivos, pois seu objetivo é registrar tudo o que a vítima digita, como senhas, mensagens e dados bancários, enviando essas informações para o atacante em segundo plano.

Perigos nos dias de hoje
Hoje em dia, esses ataques evoluíram muito além de scripts simples rodando isoladamente. No caso do ransomware, criminosos aplicam a dupla extorsão, onde além de criptografar os dados das empresas, roubam cópias antes do bloqueio e ameaçam vazar informações confidenciais na internet caso o resgate não seja pago. Existe também o modelo de Ransomware-as-a-Service (RaaS), no qual grupos vendem ou alugam infraestruturas prontas de ataque para pessoas sem conhecimento técnico avançado. Já os keyloggers atuais costumam vir embutidos em infostealers, combinando a captura de teclas com o roubo de sessões de navegador (cookies), senhas salvas e carteiras digitais, o que permite que invasores burlem até sistemas protegidos se tiverem acesso à sessão ativa.

Como se defender
Entender como o ataque é construído mostra exatamente onde precisamos fechar as portas. Contra ransomware, a defesa definitiva é manter backups offline e imutáveis seguindo a regra 3-2-1, pois cópias desconectadas da rede impedem que a criptografia atinja o backup. Para mitigar keyloggers, o uso de autenticação multifator (MFA) garante que, mesmo que a senha seja capturada, o invasor não consiga acessar a conta sem o segundo fator, enquanto gerenciadores de senhas com preenchimento automático evitam que as credenciais sejam digitadas manualmente no teclado. Somado a isso, aplicar o princípio do menor privilégio no dia a dia, manter soluções de antivírus ou EDR ativas para bloquear execuções e conexões SMTP suspeitas em segundo plano, e manter atenção constante contra engenharia social e phishing formam as principais camadas de proteção.

Concluindo
Por fim, gostaria de dizer que esse foi um dos projetos mais legais que já fiz. Achei muito interessante ver as coisas funcionando e de uma forma muito simples usando no VScode com Python, mas ao mesmo tempo, mostrando o quão simples e perigoso pode ser se usado nas mãos erradas.
