var timer = null;
var timeStart = null;

var cardTime = null;
var cardInGame = false;
var cardGameState = [];
var chosenCard = null;
var gameEnded = false;

var errors = 0;
var count = 0;
var currentCount = 0;
var game2Result = 0;

var answerRightColors = [];

var userName = prompt("Минуточку... \r\nВведите имя:");
if (!userName) userName = "Незнакомец";

var rating = read();

prepare1Game();
prepare3Game();

function startGame1() {
  prepare1Game();

  var mini = 0.1;
  var maxi = 1.5;
  var timeDelay =
    (document.getElementById("game1-slider").value * (maxi - mini)) / 100 +
    mini;

  var colors = ["red", "blue", "purple", "green", "orange", "black"];
  var randomColors = [];

  for (var i = 0; i < 6; i++) {
    var number = Math.floor(Math.random() * colors.length);
    randomColors.push(colors.splice(number, 1)[0]);
  }
  answerRightColors = randomColors;

  document.getElementById("game1-start").disabled = true;
  document.getElementById("game1-send").disabled = true;

  var box = document.getElementById("box1");

  for (var i = 0; i < randomColors.length + 1; i++) {
    var delay = timeDelay * (i + 1) * 1000;

    if (i == randomColors.length) {
      setTimeout(function () {
        box.style.backgroundColor = "";

        document.getElementById("game1-start").disabled = false;
        document.getElementById("game1-send").disabled = false;
        prepare1Game();

        timerStart();
      }, delay);
    } else {
      setTimeout(
        (function (color_local) {
          return function () {
            box.style.backgroundColor = color_local;
          };
        })(randomColors[i]),
        delay
      );
    }
  }
}

function checkColor() {
  timerStop();
  document.getElementById("game1-send").disabled = true;

  var timeEnd = new Date();
  var score = Math.round((timeEnd - timeStart) * 1000) / 1000;

  var rating1 = [];
  for (let i = 0; i < rating.length; i++) {
    if (rating[i].game === 1) rating1.push(rating[i]);
  }

  var answers = document.getElementsByClassName("game1-answer");
  var l = 0;
  for (var i = 0; i < answers.length; i++) {
    if (answers[i].value === answerRightColors[i]) l++;
  }

  var title = document.querySelector("#easy > h3");
  title.style.textAlign = "center";

  if (l === 6) {
    title.innerHTML = "Победа!";
    var badResults = 0;
    for (var i = 0; i < rating1.length; i++) {
      if (rating1[i].score > score) badResults++;
    }
    if (rating1.length > 0) badResults *= 100 / rating1.length;
    else badResults = 100;

    badResults = Math.floor(badResults * 100) / 100;

    title.innerHTML += "\r\nВы лучше, чем " + badResults + "% пользователей";
    rating.push({
      name: userName,
      score,
      game: 1,
    });

    write(rating);
    showPopup();
  } else {
    title.innerHTML = "Попробуйте ещё раз!";
  }
}

function funcMath() {
  timerStart();
  errors = 0;

  currentCount = document.getElementById("game2-slider").value;
  count = currentCount;

  document.getElementById("game2-start").disabled = true;
  document.getElementById("game2-send").disabled = false;

  funcTask();
}

function funcTask() {
  var op = ["*", "+", "-", "/"];
  var symbol = op[Math.floor(Math.random() * 4)];
  var equation = document.getElementById("equation");

  if (symbol == op[0]) {
    var a1 = Math.floor(Math.random() * (16 - 10) + 10);
    var a2 = Math.floor(Math.random() * (46 - 3) + 3);

    equation.innerHTML = a1 + " * " + a2;
    game2Result = a1 * a2;
  } else if (symbol == op[1]) {
    var a1 = Math.floor(Math.random() * (250 - 25) + 25);
    var a2 = Math.floor(Math.random() * (200 - 25) + 25);

    equation.innerHTML = a1 + " + " + a2;
    game2Result = a1 + a2;
  } else if (symbol == op[2]) {
    var a1 = Math.floor(Math.random() * (150 - 10) + 10);
    var a2 = Math.floor(Math.random() * (150 - 10) + 10);

    equation.innerHTML = Math.max(a1, a2) + " - " + Math.min(a1, a2);
    game2Result = Math.max(a1, a2) - Math.min(a1, a2);
  } else {
    var a1 = Math.floor(Math.random() * (60 - 15) + 15);
    var a2 = Math.floor(Math.random() * (100 - 20) + 20);
    while (a1 == a2 || Math.max(a1, a2) % Math.min(a1, a2) != 0) {
      a1 = Math.floor(Math.random() * (60 - 15) + 15);
      a2 = Math.floor(Math.random() * (100 - 20) + 20);
    }

    equation.innerHTML = Math.max(a1, a2) + " / " + Math.min(a1, a2);
    game2Result = Math.max(a1, a2) / Math.min(a1, a2);
  }
}

function answerTask() {
  if (document.getElementById("game2-answer").value != game2Result) errors++;

  currentCount--;

  if (currentCount == 0) {
    timerStop();

    var score =
      Math.round(((new Date() - timeStart) / (16 - count)) * 1000) / 1000;

    document.getElementById("game2-start").disabled = false;
    document.getElementById("game2-send").disabled = true;

    var title = document.querySelector("#medium > h3");
    title.style.textAlign = "center";

    if (errors >= 3) {
      title.innerHTML =
        "Попробуйте пройти тест ещё раз, вы совершили много ошибок";
    } else {
      var rating2 = [];
      for (let i = 0; i < rating.length; i++) {
        if (rating[i].game === 2) rating2.push(rating[i]);
      }

      var badResults = 0;
      for (var i = 0; i < rating2.length; i++) {
        if (rating2[i].score > score) badResults++;
      }

      if (rating2.length > 0) badResults *= 100 / rating2.length;
      else badResults = 100;

      badResults = Math.floor(badResults * 100) / 100;

      title.innerHTML = "Победа!";
      title.innerHTML += " Вы лучше, чем " + badResults + "% пользователей";
      rating.push({ name: userName, score, game: 2 });
      write(rating);

      showPopup();
    }
  } else funcTask();
}

function startCardGame() {
  cardTime = document.getElementById("game3-slider").value;
  document.getElementById("game3-start").disabled = true;

  var colors = ["red", "blue", "purple", "green", "orange", "black"];
  cardGameState = [];

  for (var i = 0; i < colors.length; i++) {
    var first = new Card(colors[i]);
    var second = new Card(colors[i]);

    first.pair = second;
    second.pair = first;

    cardGameState.push(first);
    cardGameState.push(second);
  }

  var randomCards = [];
  var length = cardGameState.length;
  for (var i = 0; i < length; i++) {
    var number = Math.floor(Math.random() * cardGameState.length);
    randomCards.push(cardGameState.splice(number, 1)[0]);
  }

  cardGameState = randomCards;

  var cards = document.getElementsByClassName("sbox");
  for (var i = 0; i < cardGameState.length; i++) {
    cards[i].style.backgroundColor = cardGameState[i].color;
  }

  var games = document.getElementsByClassName("game-button");
  for (var i = 0; i < games.length; i++) {
    games[i].disabled = true;
  }

  setTimeout(function () {
    for (var i = 0; i < cardGameState.length; i++) {
      cards[i].style.backgroundColor = "";
    }

    cardInGame = true;
    timerStart();
  }, 2000);
}

function clickSbox(sbox, i) {
  source = null;

  if (cardGameState.length > 0) source = cardGameState[i];

  if (!cardInGame || !source || source.opened) return;

  source.opened = true;
  sbox.style.backgroundColor = source.color;

  if (chosenCard) {
    cardInGame = false;
    closeCard(chosenCard.pair == source);
  } else chosenCard = source;
}

function closeCard(guessed) {
  var delay = 0;

  if (!guessed) {
    delay = 1000;
  }

  setTimeout(function () {
    var gameEnded = true;
    for (var i = 0; i < cardGameState.length; i++) {
      if (!cardGameState[i].opened) {
        gameEnded = false;
        break;
      }
    }

    if (gameEnded) {
      timerStop();
      endGame();
      document.getElementById("game3-start").disabled = false;
    } else {
      for (var i = 0; i < cardGameState.length; i++) {
        var card = cardGameState[i];

        if (!(card.opened && card.pair.opened)) {
          card.opened = false;
          card.pair.opened = false;
          document.getElementsByClassName("sbox")[i].style.backgroundColor = "";
        }
      }

      cardInGame = true;
    }

    chosenCard = null;
  }, delay);
}

function endGame() {
  var score = Math.floor((new Date() - timeStart) / 1000);

  var title = document.querySelector("#hard > h3");
  title.style.textAlign = "center";

  if (cardTime < score) {
    title.innerHTML =
      "Поражение, вам не удалось пройти игру за " + cardTime + " секунд";
    return;
  }
  var rating3 = [];
  for (let i = 0; i < rating.length; i++) {
    if (rating[i].game === 3) rating3.push(rating[i]);
  }

  var badResults = 0;
  for (var i = 0; i < rating3.length; i++) {
    if (rating3[i].score > score) badResults++;
  }

  if (rating3.length > 0) badResults *= 100 / rating3.length;
  else badResults = 100;

  badResults = Math.floor(badResults * 100) / 100;

  title.innerHTML = "Победа! Вы лучше, чем " + badResults + "% пользователей";

  rating.push({ name: userName, score, game: 3 });
  write(rating);

  showPopup();
}

function setVisibleGame(id) {
  document.getElementById("timer").innerHTML = "";

  var games = document.getElementsByClassName("game");

  for (var i = 0; i < games.length; i++) {
    if (id === games[i].id) {
      games[i].classList.remove("d-none");
    } else {
      games[i].classList.add("d-none");
    }
  }
}

function write(data) {
  localStorage.setItem("score", JSON.stringify(data));
}

function read() {
  var score = JSON.parse(localStorage.getItem("score"));
  if (!score) return [];

  return score;
}

function timerStart() {
  var timerText = document.getElementById("timer");
  timeStart = new Date();
  timer = setInterval(function () {
    var timeGone = new Date() - timeStart;
    var totalSeconds = Math.floor(timeGone / 1000);

    var minutes = Math.floor(totalSeconds / 60);
    var seconds = totalSeconds - 60 * minutes;
    if (minutes < 10) minutes = "0" + minutes;
    if (seconds < 10) seconds = "0" + seconds;

    timerText.innerHTML = minutes + ":" + seconds;
  }, 50);

  var games = document.getElementsByClassName("game-button");
  for (var i = 0; i < games.length; i++) {
    games[i].disabled = true;
  }
}

function timerStop() {
  clearInterval(timer);

  var games = document.getElementsByClassName("game-button");
  for (var i = 0; i < games.length; i++) {
    games[i].disabled = false;
  }
}

function prepare1Game() {
  var selects = document.getElementsByClassName("game1-answer");
  var colors = [
    { color: "purple", text: "Фиолетовый" },
    { color: "blue", text: "Синий" },
    { color: "black", text: "Черный" },
    { color: "red", text: "Красный" },
    { color: "green", text: "Зеленый" },
    { color: "orange", text: "Оранжевый" },
  ];

  for (var i = 0; i < selects.length; i++) {
    selects[i].innerHTML = "";

    for (var j = 0; j < colors.length; j++) {
      var opt = document.createElement("option");
      opt.value = colors[j].color;
      opt.innerHTML = colors[j].text;

      selects[i].appendChild(opt);
    }
  }
}

function prepare3Game() {
  var sboxes = document.getElementsByClassName("sbox");

  for (let i = 0; i < sboxes.length; i++) {
    const sbox = sboxes[i];

    sbox.onclick = function () {
      clickSbox(sbox, i);
    };
  }
}

function showPopup() {
  var random = Math.random() >= 0.2;
  if (random) {
    var phrases = [
      "Хей, продолжай в том же духе",
      "А ты знал, что счёт в уме тоже сильно развивает память?",
      "Если ты сможешь проходить все игры на максимальной сложности, то уверен, у тебя не будет проблем " +
        "с запоминанием стихов",
      "Тренируйся чаще",
      "Хочешь, расскажу кое-что интересное? Всем нравятся " +
        "трогательные и милые картинки. Просматривая такие фото, мы не только поднимаем себе настроение, " +
        "но и повышаем уровень концентрации внимания",
      "Сыграем еще раз?",
      "А ты показываешь восхитительные " + "результаты :3",
      "Молодец~",
      "Я так горжусь тобой",
      "Отличная работа",
      "Чем лучше память, тем " + "быстрее работает интеллект",
      "Важную роль память играет в учебной работе, в процессе которой " +
        "учащиеся должны запоминать большое количество информации~",
      "Скоро у тебя и проблем с запоминанием " + "исторических дат не будет~",
      "Помнишь даты Первой мировой, Второй мировой и Отечественной войн? " +
        "Если нет, то \nПервая мировая война - 1914 г. – 1918 г.\nВторая мировая война - 1939-1945\n" +
        "Отечественная война - 1812 г.",
    ];

    var phrase = phrases[Math.floor(Math.random() * phrases.length)];

    var bannerText = document.getElementById("banner-text");
    bannerText.innerHTML = phrase;

    var banner = document.getElementById("banner");
    banner.classList.remove("d-none");

    setTimeout(function () {
      banner.classList.add("d-none");
    }, 7000);
  }
}

class Card {
  constructor(color) {
    this.color = color;
    this.opened = false;
    this.pair = null;
  }
}
