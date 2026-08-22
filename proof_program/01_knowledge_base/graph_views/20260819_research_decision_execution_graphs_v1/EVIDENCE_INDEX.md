# نمایهٔ شواهد

همهٔ pathها نسبت به `proof_program/` هستند. هر حکم بدون شاهد کافی با `UNKNOWN` علامت خورده است.

| ID | شاهد `file:line` | استفاده |
|---|---|---|
| D01 | `00_governance/automation/workshops/FOCUSED_BRIDGE_CONTRACT_V1.json:5-24` | scope، هدف قفل‌شده، Route A/B و falsifierها |
| D02 | `00_governance/automation/workshops/FOCUSED_BRIDGE_CONTRACT_V1.json:26-36` | stageها، assigneeها، skillها و outputها |
| D03 | `00_governance/automation/workshops/FOCUSED_BRIDGE_CONTRACT_V1.json:38-67` | حملات اجباری، capها، output contract و forbidden inferenceها |
| D04 | `00_governance/decisions/DECISION-0035-w2-focused-counterexample-renewal-roadmap.md:31-44` | DAG اعلام‌شده، استقلال S01 و اجرای تک-task |
| D05 | `00_governance/decisions/DECISION-0035-w2-focused-counterexample-renewal-roadmap.md:46-61` | gateهای پذیرش route و عدم کفایت agreement/finite computation |
| D06 | `00_governance/decisions/DECISION-0035-w2-focused-counterexample-renewal-roadmap.md:63-79` | capacity، retry، سقف session و ثابت‌های proof state |
| D07 | `00_governance/automation/workshops/WORKSHOP_LIVE_STATUS.json:10-40` | snapshot زنده، taskهای done، نبود live task و hold |
| D08 | `00_governance/automation/workshops/ACTIVE_W1_CYCLE.json:2-31` | usage 70%، attempt دوم، index=5، hold reason و supersession |
| D09 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:90-113` | مالکیت workspace و role requirement هر stage |
| D10 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:116-135` | output schema خواسته‌شده و خواندن همهٔ خروجی‌های قبلی |
| D11 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:138-200` | staging، hash/size checks و input manifest |
| D12 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:204-241` | idempotency، session cap، materialization و dispatch تک-task |
| D13 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:245-289` | validation، proof constants، cardinality packet و فیلد `statement` |
| D14 | `00_governance/automation/workshops/scripts/w2_focused_controller.py:327-399` | state machine، retry محدود، hold، capacity wait و advance |
| D15 | `00_governance/automation/workshops/scripts/prepare_w2_focused_workshop.py:78-112` | preflight، quiescence، backlog و capacity gate |
| D16 | `00_governance/automation/workshops/scripts/prepare_w2_focused_workshop.py:135-219` | initialization، provenance، ledger، active state و file lock |
| D17 | `00_governance/automation/workshops/runs/20260817T074450Z__W02__focused-bridge-workshop__r02/03_output/FOCUSED_TASK_LEDGER.json:8-108` | پنج stage canonical و زمان‌های created/completed |
| D18 | `00_governance/automation/workshops/runs/20260817T074450Z__W02__focused-bridge-workshop__r02/03_output/FOCUSED_TASK_LEDGER.json:109-136` | دو materialization برای S03 بدون result canonical |
| D19 | `00_governance/automation/workshops/runs/20260817T072847Z__W02__focused-bridge-workshop__r01/03_output/PRELAUNCH_FAILURE_RECORD.json:1-12` | collision پیش از علم و repair نسخه‌دار |
| D20 | `03_discovery/runs/20260817T074450Z__W02__focused-bridge-workshop__r02/02_workers/S03_TWO_ROUTE_TOURNAMENT-A02/S03_TWO_ROUTE_TOURNAMENT_RESULT.json:305-337` | packet نخست و استفاده از `exact_statement` |
| D21 | `03_discovery/runs/20260817T074450Z__W02__focused-bridge-workshop__r02/02_workers/S03_TWO_ROUTE_TOURNAMENT-A02/S03_TWO_ROUTE_TOURNAMENT_RESULT.json:410-430` | packet دوم، `exact_statement` و theorem advantage |
| D22 | `03_discovery/runs/20260817T074450Z__W02__focused-bridge-workshop__r02/02_workers/S03_TWO_ROUTE_TOURNAMENT-A02/S03_TWO_ROUTE_TOURNAMENT_RESULT.json:523-526` | next action و ثابت‌ماندن proof state |

## UNKNOWNهای صریح

- token مصرف‌شده به تفکیک stage: `UNKNOWN`.
- هزینهٔ پولی به تفکیک stage: `UNKNOWN`.
- latency مدل در برابر queue/controller overhead: `UNKNOWN`؛ ledger فقط bracket دیواری دارد.
- critical path زمان‌وزن‌دار معتبر: `UNKNOWN`.
- پوشش تست اختصاصی برای `w2_focused_controller.py`: `UNKNOWN`؛ در منابع pin‌شدهٔ این projection شاهد test-to-controller وجود ندارد.
- پذیرش ریاضی packetهای S03: `UNKNOWN`/انجام‌نشده؛ آن‌ها author-side و non-canonical مانده‌اند.

