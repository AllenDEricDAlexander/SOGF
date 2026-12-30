# SOGF Toyota A3 Double-Loop Retrospective Template

Use this structure when converting a rework loop, Andon halt, or user correction into an institutional patch.

```markdown
# A3 Retrospective: <INCIDENT-ID / WORK-ORDER-ID>

## 1. Background & Single-Loop Symptom
- **Work Order**: <WO-ID> (<Topology Tier>)
- **Observed Defect**: <What failed verification or required human intervention>
- **Cost Impact**: <Extra rework rounds / wasted tool calls / blast radius>

## 2. Five-Whys Root Cause (Down to Institutional Gap)
1. Why did the output fail? -> <Immediate technical cause>
2. Why wasn't it caught in 1st-line self-check? -> <Missing check / assumption>
3. Why did the role charter or skill allow that assumption? -> <Institutional gap in SKILL.md, Work Order schema, or P1 CLI>

## 3. Double-Loop Countermeasure (Target Layer)
- [ ] **P1 Poka-Yoke Script** (Preferred): <Exact deterministic check added>
- [ ] **Skill SOP / Reference Update**: <Target skill path & concise rule added>
- [ ] **Role Charter Boundary**: <Target agent path & tool/scope adjustment>

## 4. Anti-Bloat & Verification Proof
- `./bin/sogf lint` status: PASS
- `./bin/sogf context-budget` delta: <+/- tokens; confirm always-on charter <= 2,000 tokens>
```
