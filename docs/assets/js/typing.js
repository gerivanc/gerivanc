/* gerivan.me · Typing Animation — Security Tips (script moved out of the page for the strict CSP) */
// Text phrases array - 216 COMPLETE sentences (12 Christmas phrases first)
const texts = [
    "Merry Christmas! The best gift for your accounts is 2FA!",
    "Feliz Natal! O melhor presente para suas contas é o 2FA!",
    "Santa checks his list twice. Check your logins with 2FA!",
    "O Papai Noel confere a lista duas vezes. Confira seus logins com 2FA!",
    "Unwrap gifts, not your passwords!",
    "Abra presentes, não suas senhas!",
    "A FIDO2 key under the tree: phishing-proof Christmas!",
    "Uma chave FIDO2 debaixo da árvore: Natal à prova de phishing!",
    "'Your package is delayed' text? Don't click, it's no Christmas gift!",
    "SMS de 'encomenda retida'? Não clique, não é presente de Natal!",
    "New Year's resolution: one unique password per account!",
    "Resolução de Ano Novo: uma senha única para cada conta!",
    "Forgot your password? Better be unique!",
    "Esqueceu a senha? Melhor que seja única!",
    "Secure password with 120 characters + 2FA: impenetrable protection against the darkest tricks of hackers!",
    "Senha segura com 120 caracteres + 2FA: segurança impenetrável contra as artimanhas mais sombrias dos hackers!",
    "2FA: One key alone won't lock the vault!",
    "2FA: Porque uma chave só não tranca o cofre!",
    "Clean code, strong password, safe life!",
    "Código limpo, senha forte, vida segura!",
    "Coding is art, but weak passwords are a trap!",
    "Programar é arte, mas senha fraca é cilada!",
    "Two-step authentication: dance with security!",
    "Autenticação em dois passos: dance com segurança!",
    "Short passwords? Hackers love shortcuts!",
    "Senhas curtas? Hackers adoram atalhos!",
    "Why 2FA? Trust is good, but verifying is better!",
    "Por que 2FA? Porque confiança é bom, mas verificar é melhor!",
    "Debugged the code, but your password's still '1234'?",
    "Debuguei o código, mas sua senha ainda é '1234'?",
    "Smart coders use 2FA and strong coffee!",
    "Programador esperto usa 2FA e café forte!",
    "Secure passwords: the firewall of your digital life!",
    "Senhas seguras: o firewall da sua vida digital!",
    "while(weakPassword) { risk += 1; } Use 2FA!",
    "while(senhaFraca) { risco += 1; } Use 2FA!",
    "Cryptography is poetry hackers can't read!",
    "Criptografia é poesia que hackers não entendem!",
    "2FA: The superpower against digital invaders!",
    "2FA: O superpoder contra invasores digitais!",
    "Passwords are like coffee: strong and unique!",
    "Senha é como café: precisa ser forte e única!",
    "Coding is easy, securing your account is the challenge!",
    "Programar é fácil, proteger sua conta é o desafio!",
    "Hackers hate 2FA more than bugs in code!",
    "Hackers odeiam 2FA mais que bugs no código!",
    "Your password is 'admin'? Seriously, let's talk!",
    "Sua senha é 'admin'? Sério, vamos conversar!",
    "2FA: Because solo passwords are so 1999!",
    "2FA: Porque senhas sozinhas são de 1999!",
    "try { strongPassword } catch(hack) { use 2FA! }",
    "try { senhaForte } catch(hack) { use 2FA! }",
    "Secure passwords: the commit that saves your life!",
    "Senhas seguras: o commit que salva sua vida!",
    "2FA on? Now your code and soul are protected!",
    "2FA ligado? Agora sim, código e alma protegidos!",
    "Weak passwords are like bugs: everyone sees them but you!",
    "Senha fraca é como bug: todo mundo vê, menos você!",
    "Strong authentication: the merge that never fails!",
    "Autenticação forte: o merge que nunca falha!",
    "Hackers try, but 2FA says 'Access denied!'",
    "Hackers tentam, mas 2FA diz 'Acesso negado!'",
    "Code with passion, protect with 2FA!",
    "Programe com paixão, proteja com 2FA!",
    "Long passwords: the regex hackers can't match!",
    "Senhas longas: a regex que hackers não passam!",
    "2FA is the patch for your digital security!",
    "2FA é o patch para sua segurança digital!",
    "Code runs smoothly, but is your password secure?",
    "Código roda liso, mas sua senha é segura?",
    "No 2FA, your account is an open pull request!",
    "Sem 2FA, sua conta é um pull request aberto!",
    "Strong password + 2FA = Hackers in 404 mode!",
    "Senha forte + 2FA = Hackers no modo 404!",
    "Write epic code, but protect it with 2FA!",
    "Escreva código épico, mas proteja com 2FA!",
    "Guard your data with a cyborg's iron fist!",
    "Proteja seus dados com o punho de ferro de um ciborgue!",
    "2FA: The quantum shield of your online fortress!",
    "2FA: O escudo quântico da sua fortaleza online!",
    "My password's a time-traveling enigma!",
    "Minha senha é um enigma que viaja no tempo!",
    "Secure code beats a hacker's evil spell!",
    "Código seguro vence o feitiço maligno de um hacker!",
    "2FA: Your digital spaceship's hyperdrive!",
    "2FA: O hiperpropulsor da sua nave digital!",
    "Weak logins invite alien invasions!",
    "Logins fracos convidam invasões alienígenas!",
    "Encrypt like a ninja, lock with 2FA!",
    "Cripte como um ninja, trave com 2FA!",
    "My password's a treasure map for cyber pirates!",
    "Minha senha é um mapa do tesouro para piratas cibernéticos!",
    "2FA turns hacks into sci-fi movie flops!",
    "2FA transforma hacks em fracassos de filmes de ficção científica!",
    "Code strong, or face the robot uprising!",
    "Programe forte, ou enfrente a revolta dos robôs!",
    "2FA: The lightsaber of your data defense!",
    "2FA: O sabre de luz da defesa dos seus dados!",
    "Hackers flee from my password's black hole!",
    "Hackers fogem do buraco negro da minha senha!",
    "Secure your stack with a wizard's ward!",
    "Proteja sua pilha com a proteção de um mago!",
    "2FA: The sonic boom of cybersecurity!",
    "2FA: O estouro sônico da cibersegurança!",
    "My login's a riddle from a lost galaxy!",
    "Meu login é um enigma de uma galáxia perdida!",
    "Code safe, or summon the digital dragons!",
    "Programe seguro, ou conjure os dragões digitais!",
    "2FA locks your account like a time vault!",
    "2FA tranca sua conta como um cofre do tempo!",
    "Weak passwords fuel the hacker's mothership!",
    "Senhas fracas alimentam a nave-mãe dos hackers!",
    "2FA: Your cyber armor against dark forces!",
    "2FA: Sua armadura cibernética contra forças sombrias!",
    "My password's a symphony hackers can't play!",
    "Minha senha é uma sinfonia que hackers não conseguem tocar!",
    "Secure code is my galactic peace treaty!",
    "Código seguro é meu tratado de paz galáctico!",
    "My 2FA is a holographic decoy for hackers!",
    "Meu 2FA é um truque holográfico para hackers!",
    "2FA: The ultimate shield of your cyber castle!",
    "2FA: O escudo supremo do seu castelo cibernético!",
    "Password strength rivals a superhero's origin!",
    "A força da senha rivaliza com a origem de um super-herói!",
    "Encrypt with a Jedi master's power, use 2FA!",
    "Cripte com o poder de um mestre jedi, use 2FA!",
    "Hackers crash against my 2FA firewall!",
    "Hackers se chocam contra meu firewall 2FA!",
    "2FA: The turbo boost of your digital shield!",
    "2FA: O turbo da sua proteção digital!",
    "My code's a fortress, 2FA is the moat!",
    "Meu código é uma fortaleza, 2FA é o fosso!",
    "Code with glory, lock with 2FA!",
    "Programe com glória, trave com 2FA!",
    "Weak passwords summon a digital storm!",
    "Senhas fracas convocam uma tempestade digital!",
    "2FA: Your shield against the dark web's claws!",
    "2FA: Seu escudo contra as garras da dark web!",
    "Strong passwords keep hackers stuck in a loop!",
    "Senhas fortes mantêm hackers presos em um loop!",
    "Code secure, live without digital fear!",
    "Programe seguro, viva sem medo digital!",
    "My password's a labyrinth hackers can't solve!",
    "Minha senha é um labirinto que hackers não resolvem!",
    "2FA: The gatekeeper of your cyber kingdom!",
    "2FA: O guardião do seu reino cibernético!",
    "Weak passwords? A hacker's open invitation!",
    "Senhas fracas? Um convite aberto para hackers!",
    "Lock your data with 2FA's cosmic key!",
    "Tranque seus dados com a chave cósmica do 2FA!",
    "My login's a puzzle from a distant star!",
    "Meu login é um quebra-cabeça de uma estrela distante!",
    "2FA: The force field around your digital soul!",
    "2FA: O campo de força ao redor da sua alma digital!",
    "Hackers stumble on my password's quantum code!",
    "Hackers tropeçam no código quântico da minha senha!",
    "Secure your bits with a dragon's fiery lock!",
    "Proteja seus bits com o cadeado ardente de um dragão!",
    "2FA: The kryptonite to hacker dreams!",
    "2FA: A criptonita dos sonhos dos hackers!",
    "Code like a hero, secure like a vault!",
    "Programe como herói, proteja como cofre!",
    "Weak passwords are a hacker's playground!",
    "Senhas fracas são o parquinho dos hackers!",
    "2FA: The guardian angel of your online world!",
    "2FA: O anjo guardião do seu mundo online!",
    "My password's a fortress in a digital storm!",
    "Minha senha é uma fortaleza em uma tempestade digital!",
    "Encrypt tight, sleep safe at night!",
    "Cripte bem, durma seguro à noite!",
    "2FA: The spell that keeps hackers at bay!",
    "2FA: O feitiço que mantém hackers afastados!",
    "Hackers can't crack my 2FA force field!",
    "Hackers não quebram meu campo de força 2FA!",
    "Strong passwords: the code to digital peace!",
    "Senhas fortes: o código para a paz digital!",
    "2FA: Your account's invisible cloak!",
    "2FA: A capa invisível da sua conta!",
    "My login's a riddle wrapped in a mystery!",
    "Meu login é um enigma envolto em mistério!",
    "Code with might, secure with 2FA's light!",
    "Programe com força, proteja com a luz do 2FA!",
    "Weak passwords spark a hacker's delight!",
    "Senhas fracas acendem a alegria dos hackers!",
    "2FA: The lock that stops the digital clock!",
    "2FA: A tranca que para o relógio digital!",
    "My password's a supernova hackers can't touch!",
    "Minha senha é uma supernova que hackers não tocam!",
    "Secure your code, or face the hacker's probe!",
    "Programe seguro, ou enfrente a sonda do hacker!",
    "2FA: The ultimate code for your data's abode!",
    "2FA: O código definitivo para a morada dos seus dados!",
    "Hackers can't dance to my password's trance!",
    "Hackers não dançam ao transe da minha senha!",
    "Lock your account with 2FA's cosmic vault!",
    "Tranque sua conta com o cofre cósmico do 2FA!",
    "Update passwords like you update code - regularly!",
    "Atualize senhas como atualiza código - regularmente!",
    "Password reuse is like using the same key for everything!",
    "Reutilizar senha é como usar a mesma chave para tudo!",
    "Security isn't a feature, it's a foundation!",
    "Segurança não é um recurso, é uma fundação!",
    "Your password should be like good code - hard to break!",
    "Sua senha deve ser como bom código - difícil de quebrar!",
    "2FA: The second lock on your digital door!",
    "2FA: A segunda fechadura na sua porta digital!",
    "Strong authentication is the first line of defense!",
    "Autenticação forte é a primeira linha de defesa!",
    "Biometrics + 2FA = Your digital DNA protection!",
    "Biometria + 2FA = Sua proteção de DNA digital!",
    "Password manager: your vault for digital keys!",
    "Gerenciador de senhas: seu cofre para chaves digitais!",
    "Security breaches start with weak authentication!",
    "Violações de segurança começam com autenticação fraca!",
    "Your account security is your digital signature!",
    "A segurança da sua conta é sua assinatura digital!"
];

// State variables
let currentTextIndex = 0;
let charIndex = 0;
let isDeleting = false;
let isPaused = false;
let timeoutId = null;
let startTime = null;
let timerInterval = null;

// Constants
const typingSpeed = 100;
const deletingSpeed = 50;
const delayBetweenTexts = 2000;

// DOM elements
const textElement = document.getElementById('typing-text');
const pauseBtn = document.getElementById('pause-btn');
const resumeBtn = document.getElementById('resume-btn');
const skipBtn = document.getElementById('skip-btn');
const phraseCounterElement = document.getElementById('phrase-counter');
const timerElement = document.getElementById('timer');
const progressBarElement = document.getElementById('progress-bar');
const particlesContainer = document.getElementById('particles');
const themeButtons = document.querySelectorAll('.theme-btn');

// Create background particles
function createParticles() {
    const particlesCount = 20;

    for (let i = 0; i < particlesCount; i++) {
        const particle = document.createElement('div');
        particle.classList.add('particle');

        particle.style.left = `${Math.random() * 100}%`;
        particle.style.animationDelay = `${Math.random() * 10}s`;
        particle.style.animationDuration = `${10 + Math.random() * 10}s`;

        particlesContainer.appendChild(particle);
    }
}

// Update progress bar
function updateProgressBar() {
    const progress = ((currentTextIndex + 1) / texts.length) * 100;
    progressBarElement.style.width = `${progress}%`;
}

// Update timer display
function updateTimer() {
    if (!startTime) return;

    const elapsedSeconds = Math.floor((Date.now() - startTime) / 1000);
    const minutes = Math.floor(elapsedSeconds / 60);
    const seconds = elapsedSeconds % 60;

    timerElement.textContent = `Time: ${minutes}:${seconds.toString().padStart(2, '0')}`;
}

// Start timer
function startTimer() {
    if (!startTime) {
        startTime = Date.now();
    }
    // Re-arm the interval separately from startTime so resuming after
    // a pause restarts the display updates instead of staying frozen
    if (!timerInterval) {
        timerInterval = setInterval(updateTimer, 1000);
    }
}

// Update status display
function updateStatus() {
    phraseCounterElement.textContent = `${isPaused ? 'Paused' : 'Playing'}: ${currentTextIndex + 1}/${texts.length}`;
    updateProgressBar();
}

// Type animation function
function type() {
    if (isPaused) return;

    const currentText = texts[currentTextIndex];

    if (isDeleting) {
        // Deleting text (decrement first so the last frame shown is the
        // fully-typed text, not a repeated one after it's already full)
        charIndex--;
        textElement.textContent = currentText.substring(0, charIndex);
        if (charIndex <= 0) {
            isDeleting = false;
            currentTextIndex = (currentTextIndex + 1) % texts.length;
            timeoutId = setTimeout(type, 500);
            updateStatus();
            return;
        }
        timeoutId = setTimeout(type, deletingSpeed);
    } else {
        // Typing text (increment first so completion is detected the
        // instant the last character is shown, instead of one frame late)
        charIndex++;
        textElement.textContent = currentText.substring(0, charIndex);

        if (charIndex >= currentText.length) {
            // Text completed
            textElement.classList.add('text-complete');
            setTimeout(() => {
                textElement.classList.remove('text-complete');
            }, 500);

            isDeleting = true;
            timeoutId = setTimeout(type, delayBetweenTexts);
            return;
        }

        timeoutId = setTimeout(type, typingSpeed);
    }
}

// Pause animation
function pauseAnimation() {
    isPaused = true;
    if (timeoutId) {
        clearTimeout(timeoutId);
    }
    if (timerInterval) {
        clearInterval(timerInterval);
        timerInterval = null; // Clear the handle so startTimer() knows to re-arm it on resume
    }
    pauseBtn.style.display = 'none';
    resumeBtn.style.display = 'inline-block';
    updateStatus();
}

// Resume animation
function resumeAnimation() {
    isPaused = false;
    pauseBtn.style.display = 'inline-block';
    resumeBtn.style.display = 'none';
    startTimer();
    updateStatus();
    type();
}

// Skip to next phrase
function skipAnimation() {
    if (timeoutId) {
        clearTimeout(timeoutId);
    }
    isDeleting = false;
    currentTextIndex = (currentTextIndex + 1) % texts.length;
    charIndex = 0;
    textElement.textContent = ''; // Keep the display in sync with the counter even while paused
    updateStatus();
    // type() returns immediately when paused, so don't rely on it to clear the text above
    if (!isPaused) {
        type();
    }
}

// Change theme
function changeTheme(theme) {
    document.body.setAttribute('data-theme', theme);

    themeButtons.forEach(btn => {
        if (btn.getAttribute('data-theme') === theme) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
}

// Initialize the application
function init() {
    createParticles();
    updateStatus();
    startTimer();
    setTimeout(type, 1000);
}

// Event listeners
document.addEventListener("DOMContentLoaded", init);

pauseBtn.addEventListener('click', pauseAnimation);
resumeBtn.addEventListener('click', resumeAnimation);
skipBtn.addEventListener('click', skipAnimation);

themeButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        changeTheme(btn.getAttribute('data-theme'));
    });
});
