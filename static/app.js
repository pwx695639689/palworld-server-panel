const numberFields = {
  rates: [
    {name: "ExpRate", label: "经验倍率", min: 0.1, max: 20, step: 0.1, base: 1, recommend: 2, help: "越高升级越快；2 倍适合休闲联机。"},
    {name: "PalCaptureRate", label: "捕获倍率", min: 0.1, max: 20, step: 0.1, base: 1, recommend: 1.5, help: "越高越容易捕获帕鲁。"},
    {name: "PalSpawnNumRate", label: "帕鲁生成倍率", min: 0.1, max: 5, step: 0.1, base: 1, recommend: 1, help: "越高同屏帕鲁越多，也更消耗性能。"},
    {name: "CollectionDropRate", label: "采集物掉落倍率", min: 0.1, max: 20, step: 0.1, base: 1, recommend: 1.5, help: "越高，采矿和采集单次获得越多。"},
    {name: "EnemyDropItemRate", label: "敌人掉落倍率", min: 0.1, max: 20, step: 0.1, base: 1, recommend: 1.5, help: "越高，击败敌人获得的物品越多。"},
    {name: "PalEggDefaultHatchingTime", label: "巨大蛋孵化时间（小时）", min: 0, max: 240, step: 0.5, base: 1, recommend: 0.5, help: "越低孵化越快；0 表示无需等待。"},
    {name: "WorkSpeedRate", label: "工作速度倍率", min: 0.1, max: 20, step: 0.1, base: 1, recommend: 1.5, help: "越高，基地生产和制造越快。"},
    {name: "PlayerDamageRateAttack", label: "玩家造成伤害倍率", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 1, help: "越高，玩家攻击伤害越高。"},
    {name: "PlayerDamageRateDefense", label: "玩家承受伤害倍率", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.8, help: "越低，玩家受到的伤害越少。"},
    {name: "PalDamageRateAttack", label: "帕鲁造成伤害倍率", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 1, help: "同时影响友方和野生帕鲁伤害。"},
    {name: "PalDamageRateDefense", label: "帕鲁承受伤害倍率", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 1, help: "越低，帕鲁受到的伤害越少。"},
    {name: "CollectionObjectRespawnSpeedRate", label: "采集物刷新间隔倍率", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.8, help: "越低刷新越快，方向与掉落倍率相反。"},
    {name: "DayTimeSpeedRate", label: "白天流逝速度", min: 0.1, max: 5, step: 0.1, base: 1, recommend: 1, help: "越高白天结束得越快。"},
    {name: "NightTimeSpeedRate", label: "夜晚流逝速度", min: 0.1, max: 5, step: 0.1, base: 1, recommend: 1.5, help: "越高夜晚结束得越快。"}
  ],
  performance: [
    {name: "GuildPlayerMaxNum", label: "公会人数上限", min: 1, max: 100, step: 1, base: 20, recommend: 8, help: "好友服通常 8 人足够。", slider: false},
    {name: "BaseCampMaxNumInGuild", label: "每个公会基地上限", min: 1, max: 10, step: 1, base: 4, recommend: 4, help: "官方上限 10；提高会增加负载。"},
    {name: "BaseCampWorkerMaxNum", label: "每个基地工作帕鲁上限", min: 1, max: 50, step: 1, base: 15, recommend: 15, help: "官方上限 50；当前服务器建议先保持 15。"},
    {name: "BaseCampMaxNum", label: "全服基地总数", min: 1, max: 1024, step: 1, base: 128, recommend: 128, help: "全服总量，提高会增加持续负载。", slider: false},
    {name: "DropItemMaxNum", label: "地图掉落物上限", min: 100, max: 50000, step: 100, base: 3000, recommend: 3000, help: "过高会增加存档和物理计算压力。", slider: false},
    {name: "MaxBuildingLimitNum", label: "每位玩家建筑上限", min: 0, max: 100000, step: 100, base: 0, recommend: 0, help: "0 表示不限制。", slider: false},
    {name: "AutoSaveSpan", label: "自动保存间隔（秒）", min: 10, max: 3600, step: 5, base: 30, recommend: 30, help: "越短越安全，但磁盘写入更频繁。", slider: false},
    {name: "SupplyDropSpan", label: "补给与陨石间隔（分钟）", min: 1, max: 10080, step: 1, base: 180, recommend: 120, help: "越低事件出现越频繁。", slider: false},
    {name: "ChatPostLimitPerMinute", label: "每分钟聊天上限", min: 1, max: 600, step: 1, base: 30, recommend: 30, help: "限制刷屏，不影响正常聊天。", slider: false}
  ]
};

const worldFields = [
  ["DeathPenalty", "死亡惩罚", "select", [["None", "无"], ["Item", "掉落物品"], ["ItemAndEquipment", "掉落物品和装备"], ["All", "掉落全部并失去队伍帕鲁"]]],
  {name: "PlayerStomachDecreaceRate", label: "玩家饥饿速度", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.7, help: "越低越不容易饿。"},
  {name: "PlayerStaminaDecreaceRate", label: "玩家体力消耗速度", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.7, help: "越低，冲刺和攀爬更持久。"},
  {name: "PalStomachDecreaceRate", label: "帕鲁饥饿速度", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.7, help: "越低，帕鲁进食间隔越长。"},
  {name: "PalStaminaDecreaceRate", label: "帕鲁体力消耗速度", min: 0.1, max: 10, step: 0.1, base: 1, recommend: 0.7, help: "越低，骑乘帕鲁续航越长。"},
  {name: "BuildObjectDeteriorationDamageRate", label: "建筑腐化速度", min: 0, max: 10, step: 0.1, base: 1, recommend: 0, help: "0 关闭基地范围外建筑腐化。"},
  ["bIsPvP", "启用 PvP", "bool"], ["bEnableFriendlyFire", "启用友军伤害", "bool"],
  ["bHardcore", "硬核模式", "bool"], ["bEnableInvaderEnemy", "启用袭击事件", "bool"],
  ["bEnableFastTravel", "启用快速传送", "bool"], ["bIsShowJoinLeftMessage", "显示加入离开消息", "bool"],
  ["bShowPlayerList", "显示玩家列表", "bool"], ["bAllowClientMod", "允许客户端模组", "bool"],
  ["bAllowGlobalPalboxExport", "允许保存帕鲁到跨界终端（导出）", "bool"],
  ["bAllowGlobalPalboxImport", "允许从跨界终端复制帕鲁（导入）", "bool"],
  ["bIsUseBackupSaveData", "启用世界自动备份", "bool"]
];

let baseline = {};
let pendingConfirm = null;

const fieldIndex = new Map([...numberFields.rates, ...numberFields.performance, ...worldFields.filter(item => !Array.isArray(item))].map(item => [item.name, item]));

const presets = {
  vanilla: Object.fromEntries([...numberFields.rates, ...worldFields.filter(item => !Array.isArray(item))].map(item => [item.name, item.base])),
  friends: Object.fromEntries([...numberFields.rates, ...worldFields.filter(item => !Array.isArray(item))].map(item => [item.name, item.recommend])),
  fast: {
    ExpRate: 3, PalCaptureRate: 2, PalSpawnNumRate: 1, CollectionDropRate: 2, EnemyDropItemRate: 2,
    PalEggDefaultHatchingTime: 0.5, WorkSpeedRate: 2, PlayerDamageRateAttack: 1.2,
    PlayerDamageRateDefense: 0.7, PalDamageRateAttack: 1, PalDamageRateDefense: 1,
    CollectionObjectRespawnSpeedRate: 0.5, DayTimeSpeedRate: 1, NightTimeSpeedRate: 2,
    PlayerStomachDecreaceRate: 0.5, PlayerStaminaDecreaceRate: 0.5,
    PalStomachDecreaceRate: 0.5, PalStaminaDecreaceRate: 0.5, BuildObjectDeteriorationDamageRate: 0
  }
};

function numberField(field) {
  const {name, label, min, max, step, base, recommend, help} = field;
  const slider = field.slider === false ? "" : `
    <div class="range-wrap">
      <input class="range-input" data-range="${name}" type="range" min="${min}" max="${max}" step="${step}" aria-label="${label}滑块">
      <div class="range-labels"><span>${min}</span><span>${max}</span></div>
    </div>`;
  return `<div class="field numeric-field" data-field="${name}">
    <div class="field-title"><span>${label}</span><span class="range-badge">面板范围 ${min}–${max}</span></div>
    <p class="field-help">${help}</p>
    ${slider}
    <div class="value-row">
      <input class="number-input" name="${name}" type="number" min="${min}" max="${max}" step="${step}" required aria-label="${label}精确值">
      <button class="value-shortcut default" type="button" data-target="${name}" data-value="${base}">原版 ${base}</button>
      <button class="value-shortcut recommend" type="button" data-target="${name}" data-value="${recommend}">建议 ${recommend}</button>
    </div>
  </div>`;
}

function worldField(field) {
  if (!Array.isArray(field)) return numberField(field);
  const [name, label, type, options] = field;
  if (type === "bool") return `<label class="field switch-field"><span>${label}</span><span class="switch"><input name="${name}" type="checkbox"><b></b></span></label>`;
  if (type === "select") return `<label class="field"><span>${label}</span><select name="${name}">${options.map(([value, text]) => `<option value="${value}">${text}</option>`).join("")}</select></label>`;
}

document.querySelector("#rates-grid").innerHTML = numberFields.rates.map(numberField).join("");
document.querySelector("#performance-grid").innerHTML = numberFields.performance.map(numberField).join("");
document.querySelector("#world-grid").innerHTML = worldFields.map(worldField).join("");

const form = document.querySelector("#settings-form");
const saveButton = document.querySelector("#save-button");
const restartButton = document.querySelector("#restart-button");
const advancedGroupOrder = ["生存与战斗", "世界功能", "PvP 与语音", "性能与同步", "网络与管理", "兼容与预留"];

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[char]));
}

function advancedField(name, spec) {
  const label = escapeHtml(spec.label || name);
  const help = escapeHtml(spec.help || "");
  const key = escapeHtml(name);
  const search = escapeHtml(`${spec.label || ""} ${name} ${spec.help || ""}`.toLowerCase());
  if (spec.type === "bool") {
    return `<label class="field switch-field advanced-field" data-search="${search}">
      <span><strong>${label}</strong><small>${help}</small><code class="advanced-key">${key}</code></span>
      <span class="switch"><input name="${key}" type="checkbox"><b></b></span>
    </label>`;
  }

  let control;
  if (spec.type === "enum") {
    control = `<select name="${key}">${spec.values.map(value => `<option value="${escapeHtml(value)}">${escapeHtml(value)}</option>`).join("")}</select>`;
  } else if (spec.type === "raw") {
    control = `<textarea name="${key}" maxlength="${spec.max}" spellcheck="false"></textarea>`;
  } else if (spec.type === "string") {
    control = `<input name="${key}" type="text" maxlength="${spec.max}">`;
  } else {
    const step = spec.type === "int" ? 1 : "any";
    const useSlider = spec.group !== "网络与管理" && ((spec.type === "float" && spec.max <= 20) || (spec.type === "int" && spec.max - spec.min <= 100));
    const slider = useSlider ? `<div class="range-wrap"><input class="range-input" data-range="${key}" type="range" min="${spec.min}" max="${spec.max}" step="${step}" aria-label="${label}滑块"><div class="range-labels"><span>${spec.min}</span><span>${spec.max}</span></div></div>` : "";
    control = `${slider}<input class="number-input" name="${key}" type="number" min="${spec.min}" max="${spec.max}" step="${step}" required aria-label="${label}精确值">`;
  }
  const range = spec.min === undefined ? "" : `<span class="range-badge">面板范围 ${spec.min}–${spec.max}</span>`;
  return `<div class="field advanced-field" data-search="${search}">
    <div class="field-title"><span>${label}</span>${range}</div>
    <p class="field-help">${help}</p>
    ${control}<code class="advanced-key">${key}</code>
  </div>`;
}

function renderAdvanced(schema) {
  const groups = new Map(advancedGroupOrder.map(name => [name, []]));
  Object.entries(schema || {}).forEach(([name, spec]) => {
    if (!groups.has(spec.group)) groups.set(spec.group, []);
    groups.get(spec.group).push(advancedField(name, spec));
  });
  const container = document.querySelector("#advanced-groups");
  container.innerHTML = [...groups.entries()].filter(([, fields]) => fields.length).map(([name, fields], index) => `
    <details class="advanced-group" ${index === 0 ? "open" : ""}>
      <summary>${escapeHtml(name)}<span>${fields.length} 项</span></summary>
      <div class="advanced-grid">${fields.join("")}</div>
    </details>`).join("");
  document.querySelector("#advanced-count").textContent = `${Object.keys(schema || {}).length} 项`;
}

function filterAdvanced(query) {
  const normalized = query.trim().toLowerCase();
  let visibleCount = 0;
  document.querySelectorAll(".advanced-field").forEach(field => {
    const visible = !normalized || field.dataset.search.includes(normalized);
    field.hidden = !visible;
    if (visible) visibleCount += 1;
  });
  document.querySelectorAll(".advanced-group").forEach(group => {
    const visible = Boolean(group.querySelector(".advanced-field:not([hidden])"));
    group.hidden = !visible;
    if (normalized && visible) group.open = true;
  });
  document.querySelector("#advanced-count").textContent = normalized ? `找到 ${visibleCount} 项` : `${document.querySelectorAll(".advanced-field").length} 项`;
}

function syncRange(name, value) {
  const range = form.querySelector(`[data-range="${name}"]`);
  if (!range) return;
  const number = Number(value);
  const clamped = Math.min(Number(range.max), Math.max(Number(range.min), number));
  range.value = clamped;
  const progress = ((clamped - Number(range.min)) / (Number(range.max) - Number(range.min))) * 100;
  range.style.setProperty("--progress", `${progress}%`);
}

function setFieldValue(name, value) {
  const input = form.querySelector(`[name="${name}"]`);
  if (!input) return;
  input.value = value;
  syncRange(name, value);
}

function toast(message, error = false) {
  const node = document.querySelector("#toast");
  node.textContent = message;
  node.className = `toast show${error ? " error" : ""}`;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => node.className = "toast", 3500);
}

async function api(path, options = {}) {
  let response;
  try {
    response = await fetch(path, options);
  } catch (error) {
    throw new Error("无法连接管理面板。请重新运行 SSH 隧道命令并保持窗口开启；当前页面中的修改仍会保留。");
  }
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || `请求失败 (${response.status})`);
  return data;
}

function setStatus(status) {
  const node = document.querySelector("#service-status");
  const state = status.ready ? "online" : status.active ? "starting" : "offline";
  const label = status.ready ? "游戏就绪" : status.active ? "启动中" : "已停止";
  node.className = `status ${state}`;
  node.innerHTML = `<i></i>${label}`;
}

function formValues() {
  const values = {};
  form.querySelectorAll("[name]").forEach(input => {
    if (input.type === "checkbox") values[input.name] = input.checked;
    else if (input.type === "number") values[input.name] = Number(input.value);
    else values[input.name] = input.value;
  });
  return values;
}

function fillForm(config) {
  form.querySelectorAll("[name]").forEach(input => {
    if (!(input.name in config)) return;
    if (input.type === "checkbox") input.checked = Boolean(config[input.name]);
    else setFieldValue(input.name, config[input.name]);
  });
  baseline = formValues();
  updateDirtyState();
}

function changedValues() {
  const current = formValues();
  return Object.fromEntries(Object.entries(current).filter(([key, value]) => value !== baseline[key]));
}

function updateDirtyState() {
  const changes = changedValues();
  const count = Object.keys(changes).length;
  const node = document.querySelector("#change-state strong");
  node.textContent = count ? `${count} 项修改尚未保存` : "没有未保存的修改";
  node.style.color = count ? "var(--amber)" : "var(--ink)";
  saveButton.disabled = count === 0;
  form.querySelectorAll("[name]").forEach(input => {
    const field = input.closest(".field");
    if (field) field.classList.toggle("changed", Object.hasOwn(changes, input.name));
  });
}

function renderBackups(backups) {
  const node = document.querySelector("#backups");
  if (!backups.length) {
    node.innerHTML = `<div class="backup-item"><span>暂无备份</span></div>`;
    return;
  }
  node.innerHTML = backups.map(item => `<div class="backup-item"><span title="${item.name}">${item.name}</span><button class="restore-button" type="button" data-backup="${item.name}">恢复</button></div>`).join("");
}

async function loadConfig() {
  document.querySelector("#refresh-button").disabled = true;
  try {
    const data = await api("/api/config");
    renderAdvanced(data.advancedSchema);
    fillForm(data.config);
    setStatus(data.status);
    renderBackups(data.backups);
    document.querySelector("#change-state span").textContent = `最后读取：${new Date().toLocaleTimeString()}`;
  } catch (error) {
    toast(error.message, true);
  } finally {
    document.querySelector("#refresh-button").disabled = false;
  }
}

async function loadLogs() {
  const node = document.querySelector("#logs");
  node.textContent = "正在读取...";
  try {
    const data = await api("/api/logs");
    node.textContent = data.logs || "暂无日志";
    node.scrollTop = node.scrollHeight;
  } catch (error) {
    node.textContent = error.message;
  }
}

function confirmAction(title, copy, details, action) {
  if (typeof details === "function") {
    action = details;
    details = "";
  }
  document.querySelector("#dialog-title").textContent = title;
  document.querySelector("#dialog-copy").textContent = copy;
  document.querySelector("#dialog-details").innerHTML = details || "";
  pendingConfirm = action;
  document.querySelector("#confirm-dialog").showModal();
}

function fieldLabel(name) {
  const input = form.querySelector(`[name="${name}"]`);
  const field = input?.closest(".field");
  return field?.querySelector(".field-title > span:first-child, strong, :scope > span")?.textContent?.trim() || name;
}

function displayValue(name, value) {
  if (/password/i.test(name)) return "••••••••";
  if (typeof value === "boolean") return value ? "开启" : "关闭";
  if (value === "") return "空";
  return String(value);
}

function changeReview(changes) {
  return `<div class="change-review">${Object.entries(changes).map(([name, value]) => `
    <div><strong>${escapeHtml(fieldLabel(name))}</strong><span>${escapeHtml(displayValue(name, baseline[name]))} → ${escapeHtml(displayValue(name, value))}</span></div>`).join("")}</div>`;
}

async function waitForGameReady() {
  for (let attempt = 0; attempt < 24; attempt += 1) {
    const data = await api("/api/status");
    setStatus(data.status);
    if (data.status.ready) return true;
    await new Promise(resolve => setTimeout(resolve, 2000));
  }
  throw new Error("配置已保存，但游戏端口在 48 秒内尚未恢复，请到维护页查看日志。");
}

async function saveChanges(changes) {
  saveButton.disabled = true;
  saveButton.textContent = "正在保存...";
  try {
    const data = await api("/api/save", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({config: changes, restart: true})});
    baseline = formValues();
    updateDirtyState();
    setStatus(data.status);
    saveButton.textContent = "等待游戏启动...";
    await waitForGameReady();
    toast(`保存成功，游戏已就绪；备份：${data.backup}`);
    await loadConfig();
  } catch (error) {
    toast(error.message, true);
  } finally {
    saveButton.textContent = "保存并重启";
    saveButton.disabled = Object.keys(changedValues()).length === 0;
  }
}

document.querySelectorAll(".tab").forEach(tab => tab.addEventListener("click", () => {
  document.querySelectorAll(".tab").forEach(item => item.classList.toggle("active", item === tab));
  document.querySelectorAll(".panel").forEach(panel => panel.classList.toggle("active", panel.dataset.panel === tab.dataset.tab));
  if (tab.dataset.tab === "maintenance") loadLogs();
}));

document.querySelectorAll(".reveal").forEach(button => button.addEventListener("click", () => {
  const input = button.previousElementSibling;
  input.type = input.type === "password" ? "text" : "password";
}));

form.addEventListener("input", event => {
  if (event.target.matches("[data-range]")) {
    const name = event.target.dataset.range;
    setFieldValue(name, event.target.value);
  } else if (event.target.matches("input[type=number][name]")) {
    syncRange(event.target.name, event.target.value);
  }
  document.querySelectorAll("[data-preset]").forEach(button => button.classList.remove("selected"));
  updateDirtyState();
});

form.addEventListener("click", event => {
  const shortcut = event.target.closest("[data-target][data-value]");
  if (!shortcut) return;
  setFieldValue(shortcut.dataset.target, shortcut.dataset.value);
  document.querySelectorAll("[data-preset]").forEach(button => button.classList.remove("selected"));
  updateDirtyState();
});

document.querySelectorAll("[data-preset]").forEach(button => button.addEventListener("click", () => {
  const values = presets[button.dataset.preset];
  Object.entries(values).forEach(([name, value]) => setFieldValue(name, value));
  document.querySelectorAll("[data-preset]").forEach(item => item.classList.toggle("selected", item === button));
  updateDirtyState();
  const names = {vanilla: "原版", friends: "好友服", fast: "快速成长"};
  toast(`已套用“${names[button.dataset.preset]}”预设，保存后生效`);
}));
form.addEventListener("submit", async event => {
  event.preventDefault();
  if (!form.reportValidity()) return;
  const changes = changedValues();
  if (!Object.keys(changes).length) return toast("没有需要保存的修改");
  confirmAction("确认保存并重启", `将保存 ${Object.keys(changes).length} 项修改。在线玩家会暂时断开。`, changeReview(changes), () => saveChanges(changes));
});

restartButton.addEventListener("click", () => confirmAction("重启帕鲁服务器", "在线玩家会断开连接，服务器通常会在几十秒内恢复。", async () => {
  restartButton.disabled = true;
  try {
    const data = await api("/api/restart", {method: "POST", headers: {"Content-Type": "application/json"}, body: "{}"});
    setStatus(data.status);
    toast("重启命令已执行，正在等待游戏端口恢复");
    await waitForGameReady();
    toast("游戏服务器已恢复就绪");
  } catch (error) { toast(error.message, true); }
  finally { restartButton.disabled = false; }
}));

document.querySelector("#backups").addEventListener("click", event => {
  const button = event.target.closest("[data-backup]");
  if (!button) return;
  const name = button.dataset.backup;
  confirmAction("恢复配置备份", `将恢复 ${name} 并重启服务器。当前配置也会先保存一份备份。`, async () => {
    try {
      const data = await api("/api/restore", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({name})});
      setStatus(data.status);
      toast("备份已恢复，服务器正在重启");
      setTimeout(loadConfig, 1800);
    } catch (error) { toast(error.message, true); }
  });
});

document.querySelector("#dialog-cancel").addEventListener("click", () => document.querySelector("#confirm-dialog").close());
document.querySelector("#dialog-confirm").addEventListener("click", async () => {
  document.querySelector("#confirm-dialog").close();
  const action = pendingConfirm;
  pendingConfirm = null;
  if (action) await action();
});
document.querySelector("#refresh-button").addEventListener("click", () => {
  if (Object.keys(changedValues()).length) {
    confirmAction("放弃未保存修改", "刷新会重新读取服务器配置，当前未保存的修改将丢失。", loadConfig);
  } else {
    loadConfig();
  }
});
document.querySelector("#reload-backups").addEventListener("click", loadConfig);
document.querySelector("#reload-logs").addEventListener("click", loadLogs);
document.querySelector("#advanced-search").addEventListener("input", event => filterAdvanced(event.target.value));

loadConfig();
setInterval(async () => {
  try {
    const data = await api("/api/status");
    setStatus(data.status);
  } catch (error) {
    const node = document.querySelector("#service-status");
    node.className = "status offline";
    node.innerHTML = "<i></i>隧道断开";
  }
}, 15000);
