"""Simplified Chinese interface text, keyed by the English source string.

A value keeps every ``{placeholder}`` of its key, and keeps a trailing ``…``:
the message log reads that as "still in progress" (``ui/message_log.py``).

Terms, used the same way throughout: case/brass 弹壳, headstamp 底标, slot 槽位,
Catch-All 兜底槽, feed 供料, feed wheel 供料轮, sort arm 分拣臂, homing 归位,
primer 底火, sorting template 分拣方案, confidence 置信度 (its floor 置信度下限),
training 训练, model 模型, cartridge 口径, serial 串口, board 控制板, parent
group 父分组, package mode 分装模式, bin 料盒, nest/pocket 料窝.
"""

from __future__ import annotations

ZH_CN: dict[str, str] = {
    # ----- pages, settings sections, themes -----
    "Sort": "分拣",
    "Models": "模型",
    "Community": "社区",
    "Train": "训练",
    "AI Config": "AI 配置",
    "Settings": "设置",
    "Camera": "相机",
    "Serial": "串口",
    "Image Processing": "图像处理",
    "Theme": "主题",
    "Import from Windows": "从 Windows 版导入",
    "This section has no settings yet.": "此部分暂无设置。",
    "Dark": "深色",
    "Light": "浅色",
    "Sepia": "复古棕",
    "Midnight Blue": "午夜蓝",
    "Gothic": "哥特",
    "Comic Book": "漫画",
    "Edit theme…": "编辑主题…",
    "Classification uses this now": "当前分类使用此方式",
    "Activates when a local model is active — see Models": "启用本地模型后可用 — 见“模型”页",
    "Activates when 'Use AI Config' or an OpenAI model is selected on Models": (
        "在“模型”页选择“使用 AI 配置”或 OpenAI 模型后可用"
    ),
    # ----- menus and docks -----
    "&File": "文件(&F)",
    "&View": "视图(&V)",
    "&Help": "帮助(&H)",
    "Open data folder": "打开数据文件夹",
    "Quit": "退出",
    "Serial Monitor": "串口监视器",
    "Classification History": "分类历史",
    "Catch-All breakdown": "兜底槽明细",
    "Catch-All": "兜底槽",
    "User Guide panel": "用户指南面板",
    "User Guide": "用户指南",
    "Themes": "主题",
    "Messages": "消息",
    "Re-dock panels": "面板归位",
    "Check for updates…": "检查更新…",
    "Export support package…": "导出支持包…",
    "About": "关于",
    "License": "许可证",
    "Drag this tab to move the panel; View → Re-dock panels brings it home.": (
        "拖动此标签可移动面板；“视图 → 面板归位”可将其复原。"
    ),
    # ----- status bar -----
    "Idle.": "空闲。",
    "Click to see every recent message in full (View → Messages).": "点击查看最近的全部消息（视图 → 消息）。",
    "Camera: disconnected": "相机：未连接",
    "Camera: connected ({width}x{height})": "相机：已连接（{width}x{height}）",
    "Camera: failed to start": "相机：启动失败",
    "Camera: error": "相机：错误",
    "Camera error: {error} — pick a device in Settings → Camera.": "相机错误：{error} — 请在“设置 → 相机”中选择设备。",
    "Camera failed to start — pick a device in Settings → Camera.": "相机启动失败 — 请在“设置 → 相机”中选择设备。",
    "Serial: disconnected": "串口：未连接",
    "Serial: disconnected ({port})": "串口：未连接（{port}）",
    "Serial: connected ({port} @ {baud}) — {firmware}": "串口：已连接（{port} @ {baud}）— {firmware}",
    "Serial: no ports": "串口：无端口",
    "Serial: no board found": "串口：未找到控制板",
    "Serial: no port selected": "串口：未选择端口",
    "Serial: failed to open {port}": "串口：无法打开 {port}",
    "Inference: {device}": "推理：{device}",
    "Sign in": "登录",
    "Sign out": "退出登录",
    "(unknown)": "(未知)",
    "Update to {version}": "更新到 {version}",
    "Restart to update": "重启以更新",
    "Model update: v{version}": "模型更新：v{version}",
    "Run error: {error}": "运行错误：{error}",
    "Test error: {error}": "测试错误：{error}",
    # ----- connecting -----
    "Auto-connecting to serial — {count} port(s) to try…": "正在自动连接串口 — 待尝试 {count} 个端口…",
    "Auto-connect: probing {port}…": "自动连接：正在探测 {port}…",
    "Auto-connect error: {error}": "自动连接出错：{error}",
    "Auto-connected to {port}.": "已自动连接到 {port}。",
    "Connecting to {port}…": "正在连接 {port}…",
    "Connected to {port}.": "已连接到 {port}。",
    "Connected to {port}. Init settings pushed.": "已连接到 {port}，初始化设置已写入。",
    "Connect error: {error}": "连接出错：{error}",
    "Init push failed: {error}": "写入初始化设置失败：{error}",
    "Failed to open {port}.": "无法打开 {port}。",
    "No serial ports detected.": "未检测到串口。",
    "No board responded on any port.": "所有端口均无控制板响应。",
    "No port selected.": "未选择端口。",
    "Serial disconnected — {detail}": "串口已断开 — {detail}",
    "link lost": "连接中断",
    "Serial disconnected": "串口已断开",
    "The board stopped responding, so the run was stopped.\n\n"
    "Check the cable and the board's power, then reconnect from Settings → Serial.": (
        "控制板停止响应，运行已停止。\n\n请检查数据线和控制板电源，然后在“设置 → 串口”中重新连接。"
    ),
    "Connect to the board first (Settings → Serial).": "请先连接控制板（设置 → 串口）。",
    "Connect to the board first": "请先连接控制板",
    "Connect to the board first.": "请先连接控制板。",
    # ----- Sort page -----
    "Nothing connected yet": "尚未连接设备",
    "Connect a board and a camera to start sorting.": "连接控制板和相机后即可开始分拣。",
    "Connect a board — Settings → Serial": "连接控制板 — 设置 → 串口",
    "Connect a camera — Settings → Camera": "连接相机 — 设置 → 相机",
    "No case captured yet": "尚未拍摄弹壳",
    "Last capture": "最近拍摄",
    "Headstamp": "底标",
    "Confidence": "置信度",
    "Show live camera": "显示实时画面",
    "No frame": "无画面",
    "No camera feed — open Camera settings": "无画面 — 打开相机设置",
    "Slots": "槽位",
    "Sorted this run": "本次已分拣",
    "Template": "方案",
    "Package-mode layout": "分装模式布局",
    "New template…": "新建方案…",
    "Edit template…": "编辑方案…",
    "Assign by headstamp…": "按底标分配…",
    "Reset counts": "计数清零",
    "Clear slots": "清空槽位",
    "Unassign every headstamp from every slot. Counts are kept.": "取消所有槽位的底标分配，计数保留。",
    "Wait until sorting has stopped before clearing the slots.": "请等分拣停止后再清空槽位。",
    "Unassign every headstamp from every slot? Every case will then drop in the Catch-All.\n\n"
    "This also empties the active sorting template, “{template}”. Other templates and the counts are kept.": (
        "要取消所有槽位的底标分配吗？之后所有弹壳都会落入兜底槽。\n\n"
        "当前分拣方案“{template}”也会被清空；其他方案和计数保留。"
    ),
    "Start": "开始",
    "Stop": "停止",
    "Manual feed": "手动供料",
    "⚙ Run options": "⚙ 运行选项",
    "Store images": "保存图像",
    "None": "无",
    "Above confidence floor": "高于置信度下限",
    "Below confidence floor": "低于置信度下限",
    "All images": "全部图像",
    "Store images enabled": "已启用保存图像",
    "Classified run images will be saved under the active model's run_images folder. "
    "This can use significant disk space over time.": (
        "分类后的运行图像会保存到当前模型的 run_images 文件夹，长期使用可能占用大量磁盘空间。"
    ),
    "Confidence floor": "置信度下限",
    "Feed timeout": "供料超时",
    " s": " 秒",
    "How long the feed sensor may sit without brass before the run drains the wheel — "
    "sorts the cases still in it and stops.": (
        "供料传感器多久未检测到弹壳后排空供料轮：分拣完轮中剩余的弹壳，然后停止。"
    ),
    "Run continuously": "连续运行",
    "After draining the wheel, keep the run going: wait for brass on the feed sensor and resume sorting "
    "when it arrives. Press Stop to end the run.": (
        "排空供料轮后不结束运行：等待供料传感器检测到弹壳，再继续分拣。按“停止”结束运行。"
    ),
    "Automatically select trays": "自动选择槽位",
    "Package mode": "分装模式",
    "Batch size": "批次大小",
    "Moderator notes ({count})": "管理员留言（{count}）",
    "Moderator note": "管理员留言",
    "A moderator has left a note about this model's feedback images. Read and acknowledge it before "
    "starting a run — open it with the “Moderator notes” button.": (
        "管理员对此模型的反馈图像留了言。请先点击“管理员留言”按钮阅读并确认，再开始运行。"
    ),
    "Feedback paused by the model's moderator.": "模型管理员已暂停反馈。",
    "Run in progress": "正在运行",
    "Stop the run before changing sorting templates — switching one reassigns every slot.": (
        "请先停止运行再更换分拣方案 — 切换方案会重新分配所有槽位。"
    ),
    "Sorting in progress": "正在分拣",
    "Loaded sorting template “{name}”.": "已加载分拣方案“{name}”。",
    "Created sorting template “{name}”.": "已创建分拣方案“{name}”。",
    "Sorting templates updated.": "分拣方案已更新。",
    "Cleared every slot in sorting template “{name}”.": "已清空分拣方案“{name}”的所有槽位。",
    "Counters reset.": "计数已清零。",
    "Catch-all counter reset.": "兜底槽计数已清零。",
    "Reset counter for slot {slot}.": "槽位 {slot} 计数已清零。",
    "{name} → Slot {slot}. Put an empty bin there; cases already in the wheel still drop in the catch-all.": (
        "{name} → 槽位 {slot}。请在该处放一个空料盒；已在供料轮中的弹壳仍会落入兜底槽。"
    ),
    "{name} → Slot {slot}, sharing that bin. Cases already in the wheel still drop in the catch-all.": (
        "{name} → 槽位 {slot}，共用该料盒。已在供料轮中的弹壳仍会落入兜底槽。"
    ),
    "AI not configured": "AI 未配置",
    "Set the endpoint, API key and model on the AI Config page first.": (
        "请先在“AI 配置”页设置服务地址、API 密钥和模型。"
    ),
    "Model not ready": "模型未就绪",
    "Stopping…": "正在停止…",
    "Run stopped.": "运行已停止。",
    "Out of brass — run finished. {flushed} in-flight case(s) were flushed to their slots.": (
        "弹壳已用完 — 运行结束。轮中剩余的 {flushed} 枚弹壳已送入各自槽位。"
    ),
    "Out of brass — {flushed} in-flight case(s) were flushed to their slots. Waiting for more brass…": (
        "弹壳已用完 — 轮中剩余的 {flushed} 枚弹壳已送入各自槽位。正在等待更多弹壳…"
    ),
    "Slot {slot} batch full ({count}). Reset it to refill.": "槽位 {slot} 本批已满（{count}）。清零后可继续装填。",
    "Package complete": "分装完成",
    "Run stopped — every slot for “{name}” is full. Empty the bins, reset their counters, then Start again.": (
        "运行已停止 — “{name}”的所有槽位都已满。请清空料盒、将计数清零，然后重新开始。"
    ),
    "(empty)": "(空)",
    "Imported from the Windows app.": "已从 Windows 版导入。",
    # ----- slot cards -----
    "Slot #{slot}": "槽位 #{slot}",
    "slot #{slot}": "槽位 #{slot}",
    "Unclassified, below floor, unmapped": "未识别、低于下限、未分配",
    "(no headstamps)": "(无底标)",
    "⟲ Reset": "⟲ 清零",
    "🔍 Click for breakdown": "🔍 点击查看明细",
    "✎ Click to edit": "✎ 点击编辑",
    # ----- Catch-All panel -----
    "Count": "数量",
    "Share": "占比",
    "Reason": "原因",
    "Routed": "已分配",
    "Below floor": "低于下限",
    "Unassigned": "未分配",
    "Unknown": "未知",
    "Upside down": "倒置",
    "Batch full": "本批已满",
    "Empty pocket": "空料窝",
    "Labels:": "标签：",
    "Top 10": "前 10",
    "ALL": "全部",
    "{caught} in catch-all of {total} sorted ({percent}%)": "兜底槽 {caught} 枚 / 已分拣 {total} 枚（{percent}%）",
    "Other: {headstamps} headstamps, {cases} cases": "其他：{headstamps} 种底标，{cases} 枚弹壳",
    "{name} → {slots} ({count} already in bin 0)": "{name} → {slots}（{count} 枚已在 0 号料盒）",
    "Assigned this session: {assignments}": "本次已分配：{assignments}",
    "{name} is already routed to slot {slots}.": "{name} 已分配到槽位 {slots}。",
    "{name} is already routed to slots {slots}.": "{name} 已分配到槽位 {slots}。",
    "{name} is already routed to slot {slots}. These cases were below the confidence floor, "
    "so they stayed in the catch-all.": "{name} 已分配到槽位 {slots}。这些弹壳低于置信度下限，因此留在兜底槽。",
    "{name} is already routed to slots {slots}. These cases were below the confidence floor, "
    "so they stayed in the catch-all.": "{name} 已分配到槽位 {slots}。这些弹壳低于置信度下限，因此留在兜底槽。",
    "Assign to empty slot": "分配到空槽位",
    "Assign {name} to empty slot": "{name} → 空槽位",
    "Assign {name} to empty slot #{slot}": "{name} → 空槽位 #{slot}",
    "Add to existing slot…": "共用槽位…",
    "No empty slot left.": "没有空槽位了。",
    "Put an empty bin in slot {slot}. Cases already in the wheel still drop in the catch-all.": (
        "请在槽位 {slot} 放一个空料盒。已在供料轮中的弹壳仍会落入兜底槽。"
    ),
    "Select a headstamp.": "请选择一个底标。",
    "This label isn't in the model, so it can't be assigned to a slot.": "模型中没有此标签，无法分配到槽位。",
    "No slot has a headstamp yet.": "还没有槽位分配了底标。",
    "Share a bin that already has brass. Cases already in the wheel still drop in the catch-all.": (
        "共用已有弹壳的料盒。已在供料轮中的弹壳仍会落入兜底槽。"
    ),
    "Reset catch-all": "兜底槽清零",
    "Zero this breakdown and the Catch-All card. Other slots and Sorted this run stay. "
    "A case already in the wheel counts from zero when it drops.": (
        "将此明细和兜底槽卡片清零，其他槽位和“本次已分拣”不变。已在供料轮中的弹壳落下时从零计数。"
    ),
    # ----- slot editor -----
    "in {slots}": "位于{slots}",
    "Anything we can't classify or that isn't mapped to a slot ends up here.": (
        "无法识别或未分配槽位的弹壳都会落到这里。"
    ),
    "Tick a headstamp to batch it into this slot. The same headstamp can fill several slots — "
    "they're filled one batch at a time.": (
        "勾选底标，将其按批次装入此槽位。同一底标可使用多个槽位，每次装满一批再换下一个。"
    ),
    "Tick a parent group (or an ungrouped headstamp) to route it here.": (
        "勾选父分组（或未分组的底标），将其分配到此槽位。"
    ),
    "Tick a headstamp to route it here. A headstamp belongs to one slot at a time.": (
        "勾选底标，将其分配到此槽位。一个底标同时只能属于一个槽位。"
    ),
    # ----- assign by headstamp -----
    "Assign by headstamp": "按底标分配",
    "Filter headstamps…": "筛选底标…",
    "Slot": "槽位",
    "Contains": "包含",
    "Showing {shown} of {total} · {unrouted} still go to the Catch-All": (
        "显示 {shown} / {total} · {unrouted} 个仍落入兜底槽"
    ),
    "{total} rows · {unrouted} still go to the Catch-All": "共 {total} 行 · {unrouted} 个仍落入兜底槽",
    "Slot {digits}… — type another digit, or Enter for slot {slot}.": (
        "槽位 {digits}… — 继续输入数字，或按 Enter 选择槽位 {slot}。"
    ),
    "{name} → Catch-All": "{name} → 兜底槽",
    "{name} → slot {slot}": "{name} → 槽位 {slot}",
    "{name} → slots {slots}": "{name} → 槽位 {slots}",
    "Parent group — its headstamps route with it": "父分组 — 组内底标随之分配",
    "There is no slot {number} — this machine's slots run 1 to {top}.": ("没有槽位 {number} — 本机槽位为 1 到 {top}。"),
    "This machine has only the Catch-All.": "本机只有兜底槽。",
    "Type to filter, then ↓ or Enter to reach the list and type a slot number. "
    "0, Delete or Backspace sends a headstamp back to the Catch-All.": (
        "输入文字筛选，按 ↓ 或 Enter 进入列表后输入槽位号。按 0、Delete 或 Backspace 将底标退回兜底槽。"
    ),
    "Parent classifications are on: a parent group carries the slot and its headstamps route with it. "
    "Type to filter, then ↓ or Enter to reach the list and type a slot number. "
    "0, Delete or Backspace sends a row back to the Catch-All.": (
        "已启用父分组：槽位分配给父分组，组内底标随之分配。输入文字筛选，按 ↓ 或 Enter 进入列表后输入槽位号。"
        "按 0、Delete 或 Backspace 将该行退回兜底槽。"
    ),
    "Package mode: a headstamp can fill several slots. Typing a slot number adds that slot, "
    "or takes it off again; 0, Delete or Backspace clears them all.": (
        "分装模式：一个底标可使用多个槽位。输入槽位号可添加该槽位，再次输入则移除；按 0、Delete 或 Backspace 全部清除。"
    ),
    # ----- headstamp manager -----
    "Headstamps — {name}": "底标 — {name}",
    "Headstamps": "底标",
    "Headstamp name": "底标名称",
    "Add headstamp": "添加底标",
    "Parents": "父分组",
    "(none)": "(无)",
    "Parent": "父分组",
    "New parent": "新父分组",
    "New": "新建",
    "Add": "添加",
    "Rename…": "重命名…",
    "Delete": "删除",
    "Save": "保存",
    "Close": "关闭",
    "Auto-suggest": "自动建议",
    "Auto-suggest parents": "自动建议父分组",
    "  (suggested)": "（建议）",
    "Parent assignments are staged — press Save to write them.": "父分组的更改尚未写入 — 点击“保存”生效。",
    "Renaming a headstamp also renames its training images on disk.": "重命名底标时，磁盘上的训练图像也会一并重命名。",
    "Added '{name}'.": "已添加“{name}”。",
    "Deleted '{name}'. Its training images were left on disk.": "已删除“{name}”，其训练图像仍保留在磁盘上。",
    "Added parent '{name}'.": "已添加父分组“{name}”。",
    "Renamed parent '{old}' to '{new}'.": "已将父分组“{old}”重命名为“{new}”。",
    "Deleted parent '{name}'.": "已删除父分组“{name}”。",
    "Renamed '{old}' to '{new}' — renaming images…": "已将“{old}”重命名为“{new}” — 正在重命名图像…",
    "Renamed '{old}' to '{new}' — 1 training image renamed.": "已将“{old}”重命名为“{new}” — 重命名了 1 张训练图像。",
    "Renamed '{old}' to '{new}' — {count} training images renamed.": (
        "已将“{old}”重命名为“{new}” — 重命名了 {count} 张训练图像。"
    ),
    "'{name}' → slot {value}.": "“{name}” → 槽位 {value}。",
    "'{name}' unassigned.": "“{name}”已取消分配。",
    "Saved.": "已保存。",
    "Duplicate": "名称重复",
    "A headstamp with that name already exists.": "已存在同名底标。",
    "A parent with that name already exists.": "已存在同名父分组。",
    "Rename headstamp": "重命名底标",
    "Rename parent": "重命名父分组",
    "New name:": "新名称：",
    "Delete headstamp": "删除底标",
    'Delete headstamp "{name}"?': "要删除底标“{name}”吗？",
    "Delete parent": "删除父分组",
    'Delete parent "{name}"? Its child headstamps will be unlinked but not deleted.': (
        "要删除父分组“{name}”吗？组内底标会解除关联，但不会被删除。"
    ),
    "Not enough headstamps to suggest parents.": "底标数量不足，无法建议父分组。",
    "No common prefixes found to suggest parent groups.": "未找到可用于建议父分组的共同前缀。",
    "All headstamps already have parents assigned.": "所有底标都已有父分组。",
    "1 suggestion applied — review and Save": "已应用 1 条建议 — 请检查后保存",
    "{count} suggestions applied — review and Save": "已应用 {count} 条建议 — 请检查后保存",
    "Unsaved changes": "未保存的更改",
    "You have unsaved parent assignments. Close without saving?": "父分组的更改尚未保存。要直接关闭吗？",
    "Clean name": "修正名称",
    "The name contains invalid characters and will be changed to:\n\n{cleaned}\n\nContinue?": (
        "名称包含无效字符，将改为：\n\n{cleaned}\n\n是否继续？"
    ),
    "Add failed": "添加失败",
    # ----- sorting template dialogs -----
    "Template name": "方案名称",
    "New Sorting Template": "新建分拣方案",
    "Edit Sorting Template": "编辑分拣方案",
    "Copy the slot assignments from “{name}”": "复制“{name}”的槽位分配",
    "Start fresh with no slot assignments": "从空白开始，不分配槽位",
    "Saved as a template for the active model. Switching templates swaps the whole slot layout.": (
        "保存为当前模型的方案。切换方案会替换整个槽位布局。"
    ),
    "Saved as a package-mode template for the active model. Switching templates swaps the whole slot layout.": (
        "保存为当前模型的分装模式方案。切换方案会替换整个槽位布局。"
    ),
    "A template for the active model. Deleting one drops its slot layout — the headstamps themselves are untouched.": (
        "当前模型的方案。删除方案会丢弃其槽位布局，底标本身不受影响。"
    ),
    "A template for the active model. This is the only one, so it can't be deleted.": (
        "当前模型的方案。这是唯一的方案，无法删除。"
    ),
    "A package-mode template for the active model. "
    "Deleting one drops its slot layout — the headstamps themselves are untouched.": (
        "当前模型的分装模式方案。删除方案会丢弃其槽位布局，底标本身不受影响。"
    ),
    "A package-mode template for the active model. This is the only one, so it can't be deleted.": (
        "当前模型的分装模式方案。这是唯一的方案，无法删除。"
    ),
    "Create": "创建",
    "Delete template": "删除方案",
    "Delete the sorting template “{name}”?\n\n"
    "Its slot assignments are lost; the headstamps themselves are untouched.": (
        "要删除分拣方案“{name}”吗？\n\n其槽位分配将丢失，底标本身不受影响。"
    ),
    "Can't create template": "无法创建方案",
    "Can't rename template": "无法重命名方案",
    "Can't delete template": "无法删除方案",
    "Enter a name for the template.": "请输入方案名称。",
    "A template named “{name}” already exists.": "已存在名为“{name}”的方案。",
    "A model needs at least one sorting template.": "每个模型至少需要一个分拣方案。",
    # ----- Train page -----
    "Active model": "当前模型",
    "Feed": "供料",
    "Label": "标签",
    "Save image": "保存图像",
    "Undo": "撤销",
    "Predicted": "预测",
    "Image processing": "图像处理",
    "Prediction time": "预测用时",
    "Breakdown": "用时明细",
    "Training": "训练",
    "Train a new checkpoint from the images above.": "用上面的图像训练新的模型文件。",
    "Sort while training": "采集时分拣",
    "Drop each labelled case into its own bin instead of the catch-all, using the label you picked.": (
        "按所选标签将每枚弹壳送入对应料盒，而不是兜底槽。"
    ),
    "Training settings…": "训练设置…",
    "Start training": "开始训练",
    "Image counts": "图像数量",
    "Click a headstamp to save the captured case under it and feed the next one.": (
        "点击底标，将已拍摄的弹壳存为该底标并供下一枚。"
    ),
    "Click Feed to capture a case.": "点击“供料”拍摄一枚弹壳。",
    "AI Config mode — activate a local model on the Models page to train.": (
        "AI 配置模式 — 请在“模型”页启用本地模型后再训练。"
    ),
    "No headstamps yet — type a label and save one.": "还没有底标 — 输入标签并保存一张图像。",
    "Delete the image you saved last. Click again to step further back.": "删除最近保存的图像，再次点击可继续往前撤销。",
    "Undo is unavailable while training runs: the trainer is reading these images.": (
        "训练期间无法撤销：训练程序正在读取这些图像。"
    ),
    "Captured. Pick a label, or click one in the counts list.": "已拍摄。请选择标签，或在数量列表中点击一个。",
    "Predicted label loaded — Save to keep it, or pick another.": "已填入预测标签 — 点击保存以采用，或另选一个。",
    "Captured. PyTorch isn't installed, so nothing was predicted.": "已拍摄。未安装 PyTorch，因此没有预测结果。",
    "Captured, nothing predicted. {reason}": "已拍摄，没有预测结果。{reason}",
    "“{name}” was downloaded from the community and is managed by its publisher, so it can't be trained here.\n\n"
    "To build on it, export it from the Models page and import the archive back as your own model.": (
        "“{name}”下载自社区，由发布者管理，不能在此训练。\n\n"
        "如需在其基础上训练，请在“模型”页将其导出，再把归档导入为自己的模型。"
    ),
    "Training needs a local model": "训练需要本地模型",
    "Classification is running over HTTP: the AI Config server does the recognising, so there is no model "
    "on this machine to train.\n\nActivate or create a local model on the Models page to train one here.": (
        "当前通过 HTTP 分类：由“AI 配置”中的服务器识别，本机没有可训练的模型。\n\n"
        "请在“模型”页启用或新建本地模型后再训练。"
    ),
    "This model is managed by its publisher": "此模型由发布者管理",
    "This model classifies over HTTP": "此模型通过 HTTP 分类",
    "“{name}” is an OpenAI model: an HTTP server does the recognising, so there is nothing on this machine "
    "to train.\n\nIts server settings and headstamps live on the AI Config page. To train locally, activate "
    "or create a ConvNeXt model on the Models page.": (
        "“{name}”是 OpenAI 模型：由 HTTP 服务器识别，本机没有可训练的内容。\n\n"
        "其服务器设置和底标在“AI 配置”页。如需本地训练，请在“模型”页启用或新建 ConvNeXt 模型。"
    ),
    "Open the Models page": "打开“模型”页",
    "Feeding…": "正在供料…",
    "Feed failed: {error}": "供料失败：{error}",
    "Camera capture failed": "相机拍摄失败",
    "Classify failed: {error}": "分类失败：{error}",
    "Saved {file}": "已保存 {file}",
    "Saved as {label}.": "已保存为 {label}。",
    "Undid the save as {label}.": "已撤销保存为 {label} 的图像。",
    "Nothing to delete for {label}: that image was already gone.": "{label} 没有可删除的图像：该图像已不存在。",
    "Couldn't undo {label}: the image could not be deleted.": "无法撤销 {label}：图像删除失败。",
    "Undo failed": "撤销失败",
    "Could not delete:\n\n{names}\n\nClick Undo to try again.": "无法删除：\n\n{names}\n\n点击“撤销”重试。",
    "Training '{name}'…": "正在训练“{name}”…",
    "Missing label": "缺少标签",
    "Pick or type a classification label.": "请选择或输入分类标签。",
    "Nothing to label yet — click Feed first.": "还没有可标注的弹壳 — 请先点击“供料”。",
    "Pick a model first": "请先选择模型",
    "Activate a model on the Models page.": "请在“模型”页启用一个模型。",
    "Capture first": "请先拍摄",
    "Click Feed before saving.": "保存前请先点击“供料”。",
    "Community model": "社区模型",
    "Training in progress": "正在训练",
    "Cancel the current run first.": "请先取消当前训练。",
    "No images": "没有图像",
    "Save at least one training image first.": "请先保存至少一张训练图像。",
    "PyTorch required": "需要 PyTorch",
    "Training needs PyTorch, which isn't installed yet.": "训练需要 PyTorch，目前尚未安装。",
    "Spawn failed": "启动训练失败",
    # ----- training settings -----
    "Training settings": "训练设置",
    "Epochs": "训练轮数",
    "Learning rate": "学习率",
    "Weight decay": "权重衰减",
    "Dropout": "Dropout",
    "Validation split": "验证集比例",
    "Image size": "图像尺寸",
    "Max workers (-1 = auto)": "最大工作进程数（-1 = 自动）",
    "Stochastic depth prob (-1 = default)": "随机深度概率（-1 = 默认）",
    "Focal loss": "Focal loss",
    "Use focal loss": "使用 Focal loss",
    "Focal gamma": "Focal gamma",
    "Stochastic weight averaging (SWA)": "随机权重平均（SWA）",
    "Use stochastic weight averaging": "使用随机权重平均",
    "SWA mode": "SWA 模式",
    "scheduled": "按计划",
    "adaptive": "自适应",
    "SWA start (fraction of epochs)": "SWA 起点（占总轮数比例）",
    "SWA accuracy threshold": "SWA 准确率阈值",
    "SWA patience (epochs)": "SWA 耐心值（轮）",
    "SWA minimum epoch": "SWA 最小轮次",
    "Train on full dataset (override val split)": "使用全部数据训练（忽略验证集比例）",
    "Freeze backbone (only train classifier)": "冻结主干网络（仅训练分类器）",
    # ----- training progress -----
    "Training progress": "训练进度",
    "Starting…": "正在启动…",
    "Training {model} — epochs={epochs} classes={classes} images={images} device={device}": (
        "正在训练 {model} — 轮数={epochs} 类别={classes} 图像={images} 设备={device}"
    ),
    "Epoch {epoch}/{total}": "第 {epoch}/{total} 轮",
    "Done": "完成",
    "Failed (rc={code})": "失败（rc={code}）",
    "Cancelled.": "已取消。",
    "Cancel training": "取消训练",
    "Cancel requested…": "已请求取消…",
    "Save log…": "保存日志…",
    "Save training log": "保存训练日志",
    "Log files — *.log (*.log)": "日志文件 — *.log (*.log)",
    "All files (*.*)": "所有文件 (*.*)",
    "Training is still running": "训练仍在进行",
    "Closing this window would leave the training subprocess running with nowhere to report.\n\n"
    "Cancel the run and close?": "关闭此窗口后，训练进程仍会运行，但无法显示进度。\n\n要取消训练并关闭吗？",
    # ----- Models page -----
    "Search models": "搜索模型",
    "All": "全部",
    "Standard": "标准",
    "Read-only": "只读",
    "Community (read-only)": "社区（只读）",
    "Use AI Config": "使用 AI 配置",
    "Route classification through the AI Config page (HTTP server).": "通过“AI 配置”页的 HTTP 服务器进行分类。",
    "Model": "模型",
    "Active": "状态",
    "● ACTIVE": "● 使用中",
    "Cartridge": "口径",
    "Type": "类型",
    "Mode": "模式",
    "Images": "图像",
    "Trained": "已训练",
    "Last trained": "上次训练",
    "yes": "是",
    "no": "否",
    "New cartridge": "新建口径",
    "New model": "新建模型",
    "Import…": "导入…",
    "Export…": "导出…",
    "Edit…": "编辑…",
    "Images…": "图像…",
    "Headstamps…": "底标…",
    "Evaluate…": "评估…",
    "Activate": "启用",
    "Select a model to activate, edit, export or delete it.": "选择一个模型以启用、编辑、导出或删除。",
    "Downloaded from the community and managed by its publisher, so it can't be trained here. "
    "To build on it, export it and import the archive back as your own.": (
        "下载自社区，由发布者管理，不能在此训练。如需在其基础上训练，请将其导出，再把归档导入为自己的模型。"
    ),
    "Active mode: AI Config.": "当前模式：AI 配置。",
    "Active model: {name} ({mode}).": "当前模型：{name}（{mode}）。",
    "Cartridge name:": "口径名称：",
    "Added cartridge '{name}'.": "已添加口径“{name}”。",
    "Cartridge '{name}' already exists.": "口径“{name}”已存在。",
    "Add a cartridge first": "请先添加口径",
    "Create a cartridge before creating a model.": "新建模型前请先新建口径。",
    "Model created.": "模型已创建。",
    "Saved '{name}'.": "已保存“{name}”。",
    "Deleted '{name}'.": "已删除“{name}”。",
    "Confirm delete": "确认删除",
    "Delete model '{name}' and all associated headstamps and training images?": (
        "要删除模型“{name}”及其所有底标和训练图像吗？"
    ),
    "Failed": "失败",
    "Cannot delete": "无法删除",
    "Cannot delete the last model in a cartridge. Add another model first.": (
        "无法删除口径下的最后一个模型。请先添加另一个模型。"
    ),
    "Cannot delete the active model. Activate another model first.": "无法删除当前模型。请先启用另一个模型。",
    "Import model archive": "导入模型归档",
    "Importing model archive…": "正在导入模型归档…",
    "Import model — security notice": "导入模型 — 安全提示",
    "A model archive contains a serialized neural network that is loaded with PyTorch. Loading a model can "
    "execute code embedded in the file, so only import models from sources you trust.\n\nImport this archive?": (
        "模型归档包含序列化的神经网络，由 PyTorch 加载。加载模型可能会执行文件中嵌入的代码，"
        "因此请只导入来源可信的模型。\n\n要导入此归档吗？"
    ),
    "Update installed model?": "更新已安装的模型？",
    'This archive is a copy of "{name}", which is already installed.': "此归档是已安装模型“{name}”的副本。",
    "Update it in place — its trained model is replaced, and its slot assignments and sorting templates are kept — "
    "or import a separate copy.": (
        "可以就地更新（替换训练好的模型，保留槽位分配和分拣方案），也可以导入为单独的副本。"
    ),
    "Update installed": "更新已安装的",
    "Import as copy": "导入为副本",
    'Updated "{name}".': "已更新“{name}”。",
    "Imported model #{number}.": "已导入模型 #{number}。",
    "Import complete": "导入完成",
    "Import failed": "导入失败",
    "Export model": "导出模型",
    "Exporting '{name}'…": "正在导出“{name}”…",
    "Wrote {path}": "已写入 {path}",
    "Export complete": "导出完成",
    "Export failed": "导出失败",
    "{title}: {error}": "{title}：{error}",
    "Model archives — *.zip (*.zip)": "模型归档 — *.zip (*.zip)",
    "All files (*)": "所有文件 (*)",
    # ----- model editor -----
    "New Model": "新建模型",
    "Edit Model": "编辑模型",
    "Name": "名称",
    "Training mode": "训练模式",
    "Primer mask size (px)": "底火遮罩大小（像素）",
    "Hide primer in cropped image": "在裁剪图像中隐藏底火",
    "Community feedback loop": "社区反馈",
    "Participate in feedback loop": "参与社区反馈",
    "Upload mode": "上传方式",
    "Instant": "即时",
    "On run complete": "运行结束后",
    "Manual": "手动",
    "{percent}%  (set by publisher)": "{percent}%（由发布者设定）",
    "Missing name": "缺少名称",
    "Please enter a model name.": "请输入模型名称。",
    "Missing cartridge": "缺少口径",
    "Pick a cartridge first.": "请先选择口径。",
    "Invalid model type": "模型类型无效",
    "Unknown model: {mode}": "未知模型：{mode}",
    "Save failed": "保存失败",
    # ----- Settings: Camera -----
    "Camera {index}": "相机 {index}",
    "Resolution": "分辨率",
    "Detect / refresh": "检测 / 刷新",
    "Apply": "应用",
    "Click Detect / refresh to probe supported resolutions.": "点击“检测 / 刷新”以探测支持的分辨率。",
    "Detecting cameras… (opens each device)": "正在检测相机…（会逐个打开设备）",
    "Detected {count} camera(s). Selected {name}.": "检测到 {count} 台相机，已选择 {name}。",
    "Detect failed: {error}": "检测失败：{error}",
    "Current: device {index} @ {width}x{height}": "当前：设备 {index} @ {width}x{height}",
    "No cameras detected.": "未检测到相机。",
    "No camera selected.": "未选择相机。",
    "Using {name} @ {width}x{height}.": "正在使用 {name} @ {width}x{height}。",
    "Camera failed to start. Check the device index.": "相机启动失败，请检查设备编号。",
    "No camera feed — press Detect / refresh or check the device.": "无相机画面 — 请点击“检测 / 刷新”或检查设备。",
    # ----- Settings: Serial -----
    "Connection": "连接",
    "Port": "端口",
    "Baud": "波特率",
    "Probe timeout (s)": "探测超时（秒）",
    "Initialize these settings on startup": "启动时写入这些设置",
    "Log serial traffic to a file": "将串口通信记录到文件",
    "Writes every line sent and received to logs/{prefix}<date-time>.log in the data folder "
    "(File → Open data folder). Takes effect immediately.": (
        "将收发的每一行写入数据文件夹中的 logs/{prefix}<日期-时间>.log（文件 → 打开数据文件夹）。立即生效。"
    ),
    "Logging serial traffic to logs/{file}.": "正在将串口通信记录到 logs/{file}。",
    "Couldn't open the serial log file; serial traffic is not being logged.": "无法打开串口日志文件，未记录串口通信。",
    "Serial traffic logging stopped.": "已停止记录串口通信。",
    "Connect": "连接",
    "Disconnect": "断开",
    "Refresh ports": "刷新端口",
    "Open serial monitor ↗": "打开串口监视器 ↗",
    "Serial disconnected.": "串口已断开。",
    "Sort arm": "分拣臂",
    "Home sorter (sortto:0)": "分拣臂归位 (sortto:0)",
    "Homed sorter (sortto:0).": "分拣臂已归位 (sortto:0)。",
    "Sort to slot": "转到槽位",
    "Sort to {slot}: not connected.": "转到槽位 {slot}：未连接。",
    "Board init settings": "控制板初始化设置",
    "Get config from board": "从控制板读取",
    "Push to board": "写入控制板",
    "Requesting config from board…": "正在从控制板读取配置…",
    "Loaded {count} value(s) from board.": "已从控制板读取 {count} 个值。",
    "Board returned no config.": "控制板未返回配置。",
    "Pushing init settings to board…": "正在将初始化设置写入控制板…",
    "Init settings pushed.": "初始化设置已写入。",
    "Serial error": "串口错误",
    "Not connected": "未连接",
    "Feed homing offset": "供料归位偏移",
    "Sort homing offset": "分拣归位偏移",
    "Feed speed": "供料速度",
    "Sort speed": "分拣速度",
    "Feed cycle steps": "供料循环步数",
    "Slot drop delay (ms)": "槽位落料延时（毫秒）",
    "Notification delay": "通知延时",
    "Motor standby (s)": "电机待机（秒）",
    "Feed motor current": "供料电机电流",
    "Sort motor current": "分拣电机电流",
    "Case fan speed": "机箱风扇转速",
    "Debounce timeout (ms)": "去抖超时（毫秒）",
    "Debounce pause (ms)": "去抖等待（毫秒）",
    "Camera LED level": "相机 LED 亮度",
    "Slot count": "槽位数量",
    "Sort slot steps": "分拣槽位步数",
    "Airdrop configuration": "Airdrop 配置",
    "Airdrop enabled": "启用 Airdrop",
    "Pre-drop delay (ms)": "落料前延时（毫秒）",
    "Signal duration (ms)": "信号时长（毫秒）",
    "Post-drop delay (ms)": "落料后延时（毫秒）",
    # ----- Settings: Image Processing -----
    "Capture": "拍摄",
    "Configuration": "配置",
    "Detection mode": "检测模式",
    "Automatic": "自动",
    "Hybrid": "混合",
    "Region (source pixels)": "区域（原图像素）",
    "X": "X",
    "Y": "Y",
    "Radius": "半径",
    "Click the raw preview to set the region centre.": "点击原始预览以设置区域中心。",
    "Accumulator scale (dp)": "累加器比例 (dp)",
    "Min center separation (px)": "最小圆心间距（像素）",
    "Edge strength (param1)": "边缘强度 (param1)",
    "Detection threshold (param2)": "检测阈值 (param2)",
    "Min case radius (px)": "弹壳最小半径（像素）",
    "Max case radius (px)": "弹壳最大半径（像素）",
    "Case brightness floor": "弹壳亮度下限",
    "End-of-run empty-nest check: a disc darker than this does not\n"
    "count as a case. Capture the EMPTY nest, read its brightness in the\n"
    "status line, set this above it — then capture a case and confirm it\n"
    "reads clear of the floor.": (
        "运行结束时的空料窝检查：比此值暗的圆面不算弹壳。\n"
        "先拍摄空料窝，在状态栏读取其亮度，将此值设得比它高；\n"
        "再拍摄一枚弹壳，确认其亮度明显高于下限。"
    ),
    "Primer mask": "底火遮罩",
    "Keep primer area only": "仅保留底火区域",
    "Hide primer": "隐藏底火",
    "Primer radius (px)": "底火半径（像素）",
    "Camera LED brightness": "相机 LED 亮度",
    "Value": "数值",
    "(sends cameraledlevel:N once idle for {delay} ms)": "（停止调节 {delay} 毫秒后发送 cameraledlevel:N）",
    "Camera LED level = {value} (saved; not connected).": "相机 LED 亮度 = {value}（已保存；未连接）。",
    "Camera LED level → {value}.": "相机 LED 亮度 → {value}。",
    "LED send failed: {error}": "LED 设置发送失败：{error}",
    "Capture failed: {error}": "拍摄失败：{error}",
    "No camera frame available.": "没有可用的相机画面。",
    "No circle detected in the selected region. Cropping to the region.": "所选区域内未检测到圆，将按区域裁剪。",
    "No circle detected within radius bounds.": "在半径范围内未检测到圆。",
    "Manual region: r={r} px at ({x}, {y}). Disc brightness {brightness} (case floor {floor}).": (
        "手动区域：r={r} 像素，位于 ({x}, {y})。圆面亮度 {brightness}（弹壳下限 {floor}）。"
    ),
    "Detected circle: r={r} px at ({x}, {y}). Disc brightness {brightness} (case floor {floor}).": (
        "检测到圆：r={r} 像素，位于 ({x}, {y})。圆面亮度 {brightness}（弹壳下限 {floor}）。"
    ),
    # ----- serial monitor -----
    "disconnected": "未连接",
    "{port} @ {baud} — disconnected": "{port} @ {baud} — 未连接",
    "no port": "无端口",
    "Notes": "备注",
    "Filter": "筛选",
    "Autoscroll": "自动滚动",
    "Timestamps": "时间戳",
    "Pause": "暂停",
    "Zoom": "缩放",
    "Clear": "清空",
    "Save…": "保存…",
    "Send": "发送",
    "No line ending": "无行尾",
    "New Line": "换行 (NL)",
    "Carriage Return": "回车 (CR)",
    "Both NL & CR": "NL 和 CR",
    "{total} lines": "{total} 行",
    "{shown} of {total} lines": "{shown} / {total} 行",
    "baud set to {baud}": "波特率已设为 {baud}",
    "could not save baud: {error}": "无法保存波特率：{error}",
    "not connected — nothing sent": "未连接 — 未发送",
    "Save serial log": "保存串口日志",
    "saved to {path}": "已保存到 {path}",
    "save failed: {error}": "保存失败：{error}",
    "Text files — *.txt (*.txt)": "文本文件 — *.txt (*.txt)",
    "probing {port} @ {baud}…": "正在探测 {port} @ {baud}…",
    "{port} did not handshake": "{port} 握手无响应",
    "disconnected — {detail}": "已断开 — {detail}",
    "disconnected — link lost": "已断开 — 连接中断",
    "skipping (Bluetooth/pseudo, connect manually from Settings → Serial): {ports}": (
        "已跳过（蓝牙/虚拟端口，可在“设置 → 串口”中手动连接）：{ports}"
    ),
    # ----- messages from outside ui/ (i18n.EXTERNAL_TEMPLATES) -----
    "Feeding (slot {slot_to_send})…": "正在供料（槽位 {slot_to_send}）…",
    "Priming feed (slot {prime_slot})…": "正在预供料（槽位 {prime_slot}）…",
    "Capturing & cropping…": "正在拍摄并裁剪…",
    "Classifying…": "正在分类…",
    "Sorting to slot {slot}…": "正在送往槽位 {slot}…",
    "Flushing to slot {slot}…": "正在排空到槽位 {slot}…",
    "Feeder empty — cancelling the pending feed…": "供料器已空 — 正在取消待执行的供料…",
    "Brass arrived — resuming.": "检测到弹壳 — 继续运行。",
    "Out of brass — flushing the wheel (slot {slot})…": "弹壳已用完 — 正在排空供料轮（槽位 {slot}）…",
    "Out of brass — {flushed} in-flight case(s) flushed to their slots.": (
        "弹壳已用完 — 轮中剩余的 {flushed} 枚弹壳已送入各自槽位。"
    ),
    "Out of brass — waiting for brass. The run resumes when a case reaches the feed sensor.": (
        "弹壳已用完 — 正在等待。弹壳到达供料传感器后继续运行。"
    ),
    "Stopped mid-flush — cases may remain in the wheel.": "排空中途停止 — 供料轮中可能仍有弹壳。",
    "Brass still flowing — resuming the run.": "仍有弹壳供入 — 继续运行。",
    "Brass detected — feeding it to the camera…": "检测到弹壳 — 正在送往相机…",
    "Brass detected — resuming the run.": "检测到弹壳 — 继续运行。",
    "Initial feed timeout": "首次供料超时",
    "Sort timeout": "分拣超时",
    "Flush failed": "排空失败",
    "Board error": "控制板错误",
    "Board error: {detail}": "控制板错误：{detail}",
    "Board error while cancelling the pending feed": "取消待执行的供料时控制板出错",
    "The board stopped answering while waiting for brass": "等待弹壳时控制板停止响应",
    "Feeder is empty but the camera still reports a case, so the end-of-brass flush cannot finish. "
    "Check the case brightness floor in Settings → Image Processing; cases may remain in the wheel.": (
        "供料器已空，但相机仍检测到弹壳，无法完成排空。请检查“设置 → 图像处理”中的弹壳亮度下限；供料轮中可能仍有弹壳。"
    ),
    "“{name}” has no trained model file yet.\n\nExpected it in:\n{folder}\n\n"
    "Train the model on the Train tab, or — if it came from the Community tab — re-download it, "
    "since an images-only share carries no model file.\n\n"
    "Sorting is stopped rather than falling back to the AI Config server — switch to “Use AI Config” "
    "on the Models tab if that's what you want.": (
        "“{name}”还没有训练好的模型文件。\n\n应位于：\n{folder}\n\n"
        "请在“训练”页训练模型；如果它来自“社区”页，请重新下载（仅含图像的分享不带模型文件）。\n\n"
        "分拣已停止，不会自动改用 AI 配置服务器；如需使用，请在“模型”页切换到“使用 AI 配置”。"
    ),
    "“{name}” points at a trained model file that isn't there:\n\n{path}\n\n"
    "This usually means the data folder was moved or renamed. Put it back, re-download the model, or re-train it.\n\n"
    "Sorting is stopped rather than falling back to the AI Config server — switch to “Use AI Config” "
    "on the Models tab if that's what you want.": (
        "“{name}”指向的模型文件不存在：\n\n{path}\n\n"
        "通常是数据文件夹被移动或重命名所致。请将其放回原处、重新下载模型或重新训练。\n\n"
        "分拣已停止，不会自动改用 AI 配置服务器；如需使用，请在“模型”页切换到“使用 AI 配置”。"
    ),
    "“{name}” has no trained model file — train it or re-download it before sorting.": (
        "“{name}”没有训练好的模型文件 — 请先训练或重新下载，再开始分拣。"
    ),
    "“{name}”: trained model file is missing — {path}": "“{name}”：模型文件缺失 — {path}",
    "“{name}” was trained with PyTorch {required}, and this machine has {have}.\n\n"
    "PyTorch reads a checkpoint written by its own version or an older one, never a newer one, "
    "so this model cannot be loaded until PyTorch is updated.\n\n"
    "Update it from the PyTorch prompt the app shows when a local model needs it, or switch to a different "
    "model on the Models page.": (
        "“{name}”使用 PyTorch {required} 训练，本机版本为 {have}。\n\n"
        "PyTorch 只能读取相同或更旧版本写出的模型文件，因此更新 PyTorch 之前无法加载此模型。\n\n"
        "请在本地模型需要 PyTorch 时弹出的提示中更新，或在“模型”页切换到其他模型。"
    ),
    "“{name}” was not trained on this machine, and PyTorch {have} is below the {floor} needed to load it "
    "safely — update PyTorch first.": (
        "“{name}”不是在本机训练的，而 PyTorch {have} 低于安全加载所需的 {floor} — 请先更新 PyTorch。"
    ),
    "AI settings saved.": "AI 设置已保存。",
    "AI settings saved to “{name}”.": "AI 设置已保存到“{name}”。",
    "That model no longer exists — nothing saved.": "该模型已不存在 — 未保存。",
    "Could not add '{name}'.": "无法添加“{name}”。",
    "'{new}' already exists.": "“{new}”已存在。",
    "Could not rename '{old}'.": "无法重命名“{old}”。",
    "Renamed '{old}' to '{new}'.": "已将“{old}”重命名为“{new}”。",
    "Removed '{name}'.": "已移除“{name}”。",
    "Cleared all headstamps.": "已清空所有底标。",
    "Loading headstamps from server…": "正在从服务器加载底标…",
    "Loaded {added} new headstamp(s) from server.": "已从服务器加载 {added} 个新底标。",
    "Capturing & classifying…": "正在拍摄并分类…",
    "No camera frame available — check Settings → Camera.": "没有可用的相机画面 — 请检查“设置 → 相机”。",
    "Signed in to the community.": "已登录社区。",
    "Signed out.": "已退出登录。",
}
