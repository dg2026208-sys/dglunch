```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>두근두근 급식실</title>

  <style>
    body {
      font-family: system-ui, sans-serif;
      max-width: 600px;
      margin: 24px auto;
      padding: 0 16px;
    }

    .row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 8px 0;
      border-bottom: 1px solid #eee;
    }

    button {
      font-size: 16px;
      padding: 6px 14px;
      border-radius: 8px;
      border: 1px solid #ccc;
      background: #fff;
      cursor: pointer;
    }

    button:disabled {
      opacity: 0.5;
      cursor: wait;
    }

    #sheetNotice {
      color: #c00;
      background: #fff;
      position: sticky;
      top: 0;
      margin: 0;
    }
  </style>
</head>

<body>

  <h1>두근두근 급식실</h1>

  <p id="info">오늘 메뉴를 불러오는 중…</p>

  <div id="menus"></div>

  <script>
    // 구글 시트 웹 앱 주소
    const SHEET_URL =
      "https://script.google.com/macros/s/AKfycbxkmruIOnT_Vvgpo2k_NVIMEYUfhvLnkrryYkUYFheriRgo7guyAZJiUKRpoy-kRIsO/exec";

    // =====================================
    // 구글 시트와 데이터를 주고받는 함수
    // 기존 함수 그대로 유지
    // =====================================

    async function callSheet(values) {
      const notice = document.getElementById("sheetNotice") || document.createElement("p");
      notice.id = "sheetNotice";
      notice.style = "color: #c00; background: #fff; position: sticky; top: 0; margin: 0;";
      document.body.prepend(notice);
      if (values.menu) { notice.textContent = ""; document.body.inert = true; }
      let result;
      try {
        result = await (await fetch(SHEET_URL + "?" + new URLSearchParams(values))).json();
      } catch (e) {
        result = { ok: false, error: "시트에 연결하지 못했습니다. SHEET_URL과 웹 앱 권한(모든 사용자)을 확인하세요." };
      }
      if (values.menu) document.body.inert = false;
      if (!result.ok) notice.textContent = "⚠️ " + result.error;
      return { counts: {}, ...result };
    }

    // =====================================
    // 나이스 급식 정보
    // =====================================

    const NEIS = "https://open.neis.go.kr/hub/mealServiceDietInfo";

    const DAY = 24 * 60 * 60 * 1000;

    const ymd = date =>
      date.toLocaleDateString("sv-SE", {
        timeZone: "Asia/Seoul"
      }).replaceAll("-", "");

    // 최근 급식 메뉴 찾기
    async function getMeal() {

      for (let week = 0; week < 15; week++) {

        const end = new Date(Date.now() - 7 * week * DAY);

        const params = new URLSearchParams({
          Type: "json",
          ATPT_OFCDC_SC_CODE: "B10",
          SD_SCHUL_CODE: "7010073",
          MMEAL_SC_CODE: "2",
          MLSV_FROM_YMD: ymd(new Date(end.getTime() - 6 * DAY)),
          MLSV_TO_YMD: ymd(end)
        });

        const data = await (await fetch(NEIS + "?" + params)).json();

        if (!data.mealServiceDietInfo) continue;

        const row = data.mealServiceDietInfo[1].row.at(-1);

        const menus = row.DDISH_NM
          .split("<br/>")
          .map(item =>
            item.replace(/\([0-9.\s]*\)/g, "").trim()
          )
          .filter(item => item);

        return {
          day: row.MLSV_YMD,
          menus: menus
        };
      }

      return null;
    }

    // =====================================
    // 날짜 안내 문구
    // =====================================

    function label(day) {

      const date =
        `${Number(day.slice(4, 6))}월 ${Number(day.slice(6, 8))}일`;

      return day === ymd(new Date())
        ? `오늘(${date}) 점심입니다.`
        : `오늘은 급식이 없어 최근 급식(${date})을 보여 줍니다.`;
    }

    // =====================================
    // 구글 시트에서 하트 수 불러오기
    // =====================================

    let hearts = {};

    async function loadHearts(day) {

      const result = await callSheet({
        date: day
      });

      if (!result.ok) {
        throw new Error("하트 정보를 불러오지 못했습니다.");
      }

      // 시트에 저장된 하트 수 사용
      hearts = result.counts || {};

      return hearts;
    }

    // =====================================
    // 하트 버튼 클릭
    // =====================================

    async function addHeart(menu, day, button) {

      // 이미 저장 중이면 중복 클릭 방지
      if (button.disabled) return;

      button.disabled = true;

      button.textContent = "저장 중...";

      try {

        // 1. 구글 시트에 하트 저장
        const saveResult = await callSheet({
          date: day,
          menu: menu
        });

        if (!saveResult.ok) {
          throw new Error("하트를 저장하지 못했습니다.");
        }

        // 2. 저장된 최신 하트 수 다시 읽기
        const result = await callSheet({
          date: day
        });

        if (!result.ok) {
          throw new Error("저장된 하트 수를 확인하지 못했습니다.");
        }

        // 3. 최신 시트 데이터 반영
        hearts = result.counts || {};

        // 4. 버튼 숫자 업데이트
        button.textContent = `❤️ ${hearts[menu] || 0}`;

      } catch (error) {

        button.textContent = `❤️ ${hearts[menu] || 0}`;

        const notice = document.getElementById("sheetNotice");

        if (notice) {
          notice.textContent = "⚠️ " + error.message;
        }

      } finally {

        button.disabled = false;

      }
    }

    // =====================================
    // 메뉴 화면 그리기
    // =====================================

    function draw(menus, day) {

      const box = document.getElementById("menus");

      box.innerHTML = "";

      for (const menu of menus) {

        const row = document.createElement("div");

        row.className = "row";

        // 메뉴 이름
        const name = document.createElement("span");

        name.textContent = menu;

        // 하트 버튼
        const button = document.createElement("button");

        button.textContent = `❤️ ${hearts[menu] || 0}`;

        // 클릭하면 구글 시트에 저장
        button.onclick = () => {
          addHeart(menu, day, button);
        };

        row.append(name, button);

        box.append(row);
      }
    }

    // =====================================
    // 프로그램 시작
    // =====================================

    async function start() {

      const info = document.getElementById("info");

      try {

        // 1. 급식 메뉴 가져오기
        const meal = await getMeal();

        if (!meal) {
          info.textContent = "급식을 찾지 못했습니다.";
          return;
        }

        info.textContent =
          label(meal.day) + " 좋아하는 메뉴에 하트를 눌러 주세요.";

        // 2. 구글 시트에서 하트 수 가져오기
        await loadHearts(meal.day);

        // 3. 메뉴 화면 표시
        draw(meal.menus, meal.day);

      } catch (error) {

        info.textContent =
          "급식 또는 하트 정보를 불러오지 못했습니다. 잠시 뒤 새로고침하세요.";

      }
    }

    // 실행
    start();

  </script>

</body>
</html>
```
