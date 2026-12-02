"""Articles on warehouse efficiency, reliable data, and production AI.

Stable article IDs, slugs, and ordering preserve public links and publication order.
Examples are illustrative; client outcomes and environmental savings are not implied.
"""

from markupsafe import Markup


BLOG_DESCRIPTION = (
    'Field notes from Tera Earlywine on the cost of technology, AI at work, '
    'and the engineering decisions behind both.'
)

BIGQUERY_COMPUTE = {
    'title': 'Google Cloud: optimizing BigQuery computation',
    'url': 'https://docs.cloud.google.com/bigquery/docs/best-practices-performance-compute',
}
CARBON_METHODOLOGY = {
    'title': 'Google Cloud: Carbon Footprint methodology',
    'url': 'https://docs.cloud.google.com/carbon-footprint/docs/methodology',
}
FINOPS_SUSTAINABILITY = {
    'title': 'FinOps Foundation: sustainability',
    'url': 'https://www.finops.org/framework/capabilities/sustainability/',
}


def _article(identifier, slug, title, category, dek, sections, *, next_step):
    word_count = sum(
        len(paragraph.split())
        for section in sections
        for paragraph in section['paragraphs']
    )
    return {
        'id': identifier,
        'slug': slug,
        'title': title,
        'category': category,
        'dek': dek,
        'read_minutes': max(1, round(word_count / 200)),
        'sections': sections,
        'next_step': next_step,
    }


def _section(title, *paragraphs, sources=()):
    return {'title': title, 'paragraphs': list(paragraphs), 'sources': list(sources)}


ARTICLES = [
    _article(
        1, 'small-systems-clear-ownership', 'Less warehouse waste. Clear ownership.',
        'Warehouse efficiency',
        'A focused diagnostic connects unnecessary processing to a business owner and a measurable next step.',
        [
            _section(
                'Start with one consequential workflow',
                'A rising warehouse bill can leave a data leader with several plausible explanations: more business activity, repeated processing, unused capacity, or a change in commercial terms. Each explanation calls for different work. A useful starting point is one reporting or operational workflow whose cost, timing, and owner can be established.',
                'For a financial-services or fintech team, that boundary could be a reconciliation output, a finance report, or an operational dataset. The workload owner identifies its consumers, required freshness, and failure consequences. Query and billing history then show where the investigation should begin.',
            ),
            _section(
                'Give every proposed change an acceptance owner',
                'An optimization becomes reviewable when the team can state what will change and what must remain true. A refresh schedule may be excessive, but the report still has a deadline. Two transformations may overlap, but their definitions may differ. An accountable owner resolves those tradeoffs before a change reaches production.',
                'The diagnostic records a baseline, the suspected source of waste, the evidence needed to test it, and the conditions for accepting a result. Cost, resource use, output quality, and freshness belong in that comparison. Estimated savings remain assumptions until a comparable production measurement supports them.',
            ),
            _section(
                'Turn the findings into an investment decision',
                'The first step is a small workload inventory with an owner, business output, schedule, and available operating evidence for each item. A Warehouse Cost Diagnostic develops that inventory into ranked improvements, effort assumptions, and a measurement plan. The sponsor can then authorize a bounded implementation, request more evidence, or leave a workload unchanged.',
            ),
        ], next_step=('service', 'warehouse-cost-diagnostic'),
    ),
    _article(
        2, 'the-work-after-the-demo', 'Before AI scales, examine what the platform repeats.',
        'Production AI',
        'Repeated data preparation can become a production constraint long before model quality does.',
        [
            _section(
                'A convincing demo can hide repeated work',
                'An AI demonstration may produce a useful result from a small dataset while concealing how that result was prepared. A larger rollout can repeat extraction, transformation, retrieval, and review for every request. The business sponsor sees a promising capability; the platform team inherits the processing pattern behind it.',
                'In a financial-services workflow, several assistants might depend on the same approved customer or transaction context. The investigation starts by tracing one completed task back through its sources. It records which steps are repeated, which inputs change, and which outputs genuinely need to be recalculated.',
            ),
            _section(
                'Reuse requires a clear data contract',
                'Google Cloud recommends avoiding repeated transformations and repeated joins in BigQuery, and considering persisted results where appropriate. That guidance provides a useful technical investigation path. It does not establish that every shared result should be cached or that a particular workload will save money.',
                'A reusable dataset needs a definition, an owner, a freshness requirement, and access controls. Customer-specific permissions and later corrections still apply. A team can compare one proposed shared transformation against the current path, including the storage, refresh, and maintenance work the change introduces.',
                sources=(BIGQUERY_COMPUTE,),
            ),
            _section(
                'Evaluate a complete business outcome',
                'A production evaluation should follow the task through its final destination. For an assistant preparing an operational review, that includes source quality, permitted actions, a review decision, and a record of the accepted result. Missing information, a failed dependency, or an uncertain external write needs a defined recovery path.',
                'The measurement plan pairs quality and latency with cost and resource use per successful outcome. It also records total demand, retries, and human effort. A cheaper individual request can coexist with more total processing, particularly when usage grows or unsuccessful attempts accumulate.',
            ),
            _section(
                'Choose the next stage from the evidence',
                'The practical first step is a map of one AI workflow showing every data preparation step, its owner, and how often it runs. Unnecessary warehouse work points toward a Warehouse Cost Diagnostic. Unclear definitions, dependencies, or access boundaries point toward a review of your data sources and their owners.',
                'Once the foundation and business owner are established, a production pilot can test one integrated workflow against agreed acceptance criteria. The resulting evidence supports a decision to scale, revise, or stop. A successful demonstration alone leaves those production questions open.',
            ),
        ], next_step=('article', 'ai-workflow-production-evidence'),
    ),
    _article(
        3, 'designing-for-the-long-run', 'An efficient platform needs an operating plan.',
        'Reliable data',
        'Cost and reliability improvements depend on the decisions that follow implementation.',
        [
            _section(
                'Make the improvement maintainable',
                'A warehouse change can pass validation and still lose its value when a new consumer arrives or a business rule changes. Platform leaders need a record of why the change was made, what it protects, and which conditions would justify revisiting it. That record connects the technical decision to the people who inherit it.',
                'A useful operating plan identifies the workload owner, expected output, freshness target, resource baseline, and recovery path. Retention and access requirements remain part of the design. The team can then recognize when a previously reasonable optimization has become unsuitable.',
            ),
            _section(
                'Review value alongside reliability',
                'A recurring review can compare workload demand, cost, resource use, quality exceptions, and incidents with the accepted baseline. New data products and repeated rework deserve attention because they may change both the service promise and its operating cost.',
                'The first step is to assign a review owner and select one previously implemented change for a follow-up check. A recurring service review gives that practice a defined capacity and cadence, linking the monthly service review to an improvement backlog and quarterly roadmap.',
            ),
        ], next_step=('article', 'the-value-of-a-quiet-default'),
    ),
    _article(
        4, 'a-dashboard-needs-a-decision', 'Does a dashboard need to refresh every five minutes?',
        'Warehouse efficiency',
        'The right refresh interval follows the business decision, source timing, and downstream dependencies.',
        [
            _section(
                'A busy schedule is a reason to investigate',
                'A finance dashboard may refresh throughout the day even when its users make a daily decision. That pattern can justify an investigation, but the viewing schedule alone is insufficient evidence for slowing the pipeline. Another report, operational queue, or control may depend on the same tables.',
                'The workload owner first identifies who consumes the output, when the source actually changes, and how late information can arrive before the decision is affected. A five-minute schedule may be justified for one consumer and unnecessary for another. The goal is an explicit service requirement.',
            ),
            _section(
                'An illustrative comparison',
                'Consider a hypothetical dashboard that runs continuously, with no failed runs, backfills, or additional consumers. A five-minute schedule triggers 288 runs in 24 hours. An hourly schedule triggers 24. That is 264 fewer scheduled runs, or about 91.7% fewer runs.',
                'This is scheduling arithmetic, not a measured client result. It does not establish a 91.7% reduction in cost, electricity, or emissions. Query shape, caching, capacity commitments, source volume, retries, and any catch-up processing affect the actual result. An hourly refresh is only a candidate if it satisfies the business requirement.',
            ),
            _section(
                'Separate display refresh from warehouse work',
                'A dashboard reload may use a cached result, while a background transformation may execute independently of the dashboard. Query history and orchestration records help identify which activity actually causes processing. The investigation should follow the relevant job chain instead of treating each page refresh as a warehouse query.',
                'The team can then examine whether the workflow reads unnecessary data or repeats transformations. BigQuery guidance on query computation provides a technical companion for that review. The selected change may involve the query, the schedule, the dependency chain, or a combination of them.',
                sources=(BIGQUERY_COMPUTE,),
            ),
            _section(
                'Test one change against the service promise',
                'A bounded trial compares equivalent outputs and representative workload volumes before and after a proposed change. The record includes scheduled and actual runs, bytes scanned or compute time, attributable cost, output quality, and the time information becomes usable. Peak periods and late-arriving corrections need representation.',
                'The owner agrees on the maximum acceptable delay and a rollback condition before the trial starts. A lower processing count has limited value if it causes missed reporting deadlines or creates extra manual reconciliation.',
            ),
            _section(
                'A useful first step',
                'A data leader can begin with one dashboard and a short inventory of its consumers, source update times, upstream jobs, and freshness requirements. A Warehouse Cost Diagnostic turns that evidence into a prioritized change and measurement plan. Any expected savings remain qualified until the operating comparison is complete.',
            ),
        ], next_step=('article', 'sql-techniques-and-the-bottom-line'),
    ),
    _article(
        5, 'the-shape-of-a-handoff', 'A delivery handoff needs an acceptance owner.',
        'Delivery & ownership',
        'Partner work moves forward when responsibility extends through validation and operational handoff.',
        [
            _section(
                'Define the workstream at the boundary',
                'A consultancy engaging an independent data specialist needs more than a task list. The delivery lead should be able to name the workstream, client dependencies, required artifacts, and person authorized to accept the result. A migration checkpoint or warehouse improvement is easier to coordinate when those boundaries are explicit.',
                'The handoff record includes what changed, how it was validated, unresolved issues, rollback instructions, and the operational owner. The partner and specialist also establish who coordinates client access and who controls changes to scope. These decisions reduce the amount of delivery work hidden between teams.',
            ),
            _section(
                'Start with one reviewable milestone',
                'A practical first step is to write the acceptance conditions for one delivery milestone and walk through them with the receiving team. Assign someone to coordinate the handoff and carry unresolved issues into the next service review.',
            ),
        ], next_step=('service', 'fractional-data-leadership'),
    ),
    _article(
        6, 'an-agent-needs-an-edge', 'An AI agent needs an operating boundary.',
        'Production AI',
        'Permitted actions, escalation, and recovery belong in the production scope.',
        [
            _section(
                'Make authority explicit',
                'A prototype can leave permissions implicit because its creator supervises every attempt. A deployed workflow needs an explicit answer about which data it can read, which systems it can change, and which decisions require a person. The functional owner and platform owner have different responsibilities in setting that boundary.',
                'A useful first step is an action inventory for one workflow. Each action records its required permission, observable result, and escalation condition. Uncertain outcomes need a recovery path before another attempt repeats an external change.',
            ),
            _section(
                'Evaluate the boundary as part of acceptance',
                'A production pilot should exercise denied access, missing evidence, partial completion, and requests outside the agreed scope. Acceptance includes whether the workflow stops or escalates appropriately. Successful task execution and appropriate restraint both matter to the operating team.',
            ),
        ], next_step=('article', 'ai-workflow-production-evidence'),
    ),
    _article(
        7, 'make-the-exception-visible', 'Data exceptions need an owner and a queue.',
        'Reliable data',
        'Unresolved records can create repeated processing and hidden reconciliation work.',
        [
            _section(
                'Trace the rework',
                'A pipeline may finish while leaving ambiguous records for a person to resolve. If those records reappear on every run, the team pays in processing and repeated investigation. The visible symptom may be a growing exception count, late reporting, or a spreadsheet maintained outside the platform.',
                'An exception record should retain the original input, the reason it is held, the affected business output, and the person able to resolve it. A later decision needs a traceable connection to the corrected result so the same uncertainty does not quietly return.',
            ),
            _section(
                'Choose one recurring exception',
                'The first investigation can follow one recurring exception through its processing attempts and manual handoffs. That evidence helps distinguish a source-quality issue from a missing business rule or recovery design. A Reliability Office can use the pattern to prioritize an improvement and verify whether rework falls after the change.',
            ),
        ], next_step=('article', 'designing-a-calm-workflow'),
    ),
    _article(
        8, 'a-smaller-first-release', 'The first release needs one complete outcome.',
        'Delivery & ownership',
        'A bounded implementation makes value, constraints, and adoption easier to assess.',
        [
            _section(
                'Scope around a business decision',
                'A platform improvement becomes difficult to evaluate when the first release touches many workflows without finishing any of them. A bounded release can focus on one critical output, with a named consumer, a measurable baseline, and an agreed acceptance owner.',
                'That scope still includes validation, deployment, recovery, and handoff. A narrower input set or a temporary review step can make delivery manageable, provided the final output remains useful and the limitations are explicit.',
            ),
            _section(
                'Use acceptance to choose the next scope',
                'The practical first step is a short release brief stating the output, dependencies, acceptance checks, and decision the evidence will support. A migration plan can place that milestone within a migration sequence. Expansion follows demonstrated value and available delivery capacity.',
            ),
        ], next_step=('article', 'the-shape-of-a-handoff'),
    ),
    _article(
        9, 'data-with-a-definition', 'A shared metric needs a shared definition.',
        'Reliable data',
        'Conflicting definitions can turn reporting and AI preparation into repeated reconciliation.',
        [
            _section(
                'Investigate meaning before arithmetic',
                'Two finance reports may disagree because they use different event dates, inclusion rules, or correction windows. Both calculations can be internally consistent while answering different questions. Rebuilding either query before resolving that distinction can preserve the disagreement.',
                'A useful first step is a definition record for one contested metric: business purpose, included records, excluded records, timing, and owner. A small set of boundary examples makes the differences reviewable across finance, operations, and engineering.',
            ),
            _section(
                'Make the definition part of the foundation',
                'A data foundation plan connects those decisions to data contracts, quality checks, and ownership. A shared transformation becomes a credible efficiency opportunity only after the team establishes that its consumers require the same meaning and acceptable freshness.',
            ),
        ], next_step=('demo', 'sample'),
    ),
    _article(
        10, 'show-the-work-that-matters', 'Production AI needs reviewable evidence.',
        'Production AI',
        'The reviewer needs sources, checks, and unresolved issues that support an acceptance decision.',
        [
            _section(
                'Design evidence around the result',
                'An AI-generated operational summary may sound complete while relying on stale data or an unresolved exception. A long execution log does little to help a reviewer identify those conditions. The evidence should explain the source period, material assumptions, checks performed, and remaining uncertainty.',
                'A practical starting point is one representative output and the decision its reviewer must make. The team can then define which evidence permits acceptance, which discrepancy requires correction, and which missing input prevents a decision.',
            ),
            _section(
                'Measure review effort as well as model behavior',
                'A production pilot can include this evidence package in its acceptance criteria. Review time, correction effort, and successful outcomes belong alongside quality, latency, and operating cost. A faster draft only creates value when the complete review path produces a usable result.',
            ),
        ], next_step=('article', 'audit-agent-proof-of-concept'),
    ),
    _article(
        11, 'the-cost-of-a-hidden-rule', 'Hidden business rules create repeated warehouse work.',
        'Warehouse efficiency',
        'An undocumented exception can spread into duplicate transformations and manual corrections.',
        [
            _section(
                'Follow the workaround to its owner',
                'A special-case adjustment may begin in one report and later appear in several pipelines. Each copy adds processing and another place for the rule to drift. The investigation should establish why the adjustment exists, who can change it, and whether all consumers require the same behavior.',
                'A useful first step is an inventory of one repeated rule, its implementations, and its downstream consumers. The team can compare representative records and identify intentional differences before proposing a shared definition.',
            ),
            _section(
                'Measure the full replacement',
                'A diagnostic can rank the candidate by processing cost, maintenance effort, and business risk. Consolidation also introduces ownership and change-management requirements. The replacement should be evaluated with equivalent outputs and a plan for retiring obsolete jobs; duplicated work remains until those jobs actually stop.',
            ),
        ], next_step=('article', 'sql-techniques-and-the-bottom-line'),
    ),
    _article(
        12, 'a-note-to-my-future-self', 'Decision records that survive a handoff.',
        'Delivery & ownership',
        'A short explanation can preserve the reason behind a platform change.',
        [
            _section(
                'Preserve the conditions behind the choice',
                'An optimization may look unnecessary months later when its original constraint has been forgotten. A concise decision record captures the business output, considered alternatives, selected approach, and condition that would trigger a review. It also points to validation evidence and an accountable owner.',
                'The first step is to document one recent warehouse change while its reasoning is still available. A record tied to a release is easier to maintain than a general description detached from the system it explains.',
            ),
            _section(
                'Make the record part of delivery',
                'A data platform plan can establish the decision records needed for architecture, retention, ownership, and migration. Those records help a receiving team understand which assumptions remain valid and which require a new decision as the platform grows.',
            ),
        ], next_step=('article', 'the-shape-of-a-handoff'),
    ),
    _article(
        13, 'a-retry-is-a-design-choice', 'Retries need evidence before another attempt.',
        'Production AI',
        'An uncertain response can conceal a completed action and make repetition costly.',
        [
            _section(
                'Distinguish failure from an unknown outcome',
                'When an external request times out, the receiving system may already have completed the action. A repeated attempt could create another record or duplicate a downstream task. That distinction matters in AI workflows that coordinate actions across several systems.',
                'A practical investigation follows one interrupted action from its original request to the destination. Stable request identities and available destination records can help establish what happened. If the result cannot be established, the workflow should preserve the uncertainty and route it for resolution.',
            ),
            _section(
                'Include recovery in the production scope',
                'A production pilot should test interrupted actions and duplicate attempts with agreed recovery behavior. The operating measures include unresolved outcomes and recovery effort as well as successful tasks. Repeated activity should not be mistaken for additional business value.',
            ),
        ], next_step=('article', 'useful-automation-has-a-receipt'),
    ),
    _article(
        14, 'freshness-is-part-of-quality', 'Freshness is a service requirement.',
        'Warehouse efficiency',
        'The acceptable age of data sets a boundary for schedule optimization.',
        [
            _section(
                'Define when the output becomes useful',
                'Correct data can still arrive too late for reconciliation or operational review. Conversely, a pipeline may run frequently without delivering new information because its source changes less often. Both situations require a definition of freshness tied to the business output.',
                'The first step is to record source update time, processing completion, covered period, and the latest acceptable delivery time for one workload. Its downstream consumers may have different expectations, so the workload owner needs to confirm the tightest applicable requirement.',
            ),
            _section(
                'Keep freshness in the comparison',
                'A Warehouse Cost Diagnostic can use that requirement to assess refresh frequency and unnecessary processing. A candidate change needs a visible stale-data state and a recovery plan if the requirement is missed. Lower resource use only supports acceptance when the output remains fit for its intended decision.',
            ),
        ], next_step=('article', 'a-dashboard-needs-a-decision'),
    ),
    _article(
        15, 'designing-a-calm-workflow', 'Operational alerts need a decision.',
        'Reliable data',
        'A notification earns attention when its impact, owner, and next action are clear.',
        [
            _section(
                'Connect the alert to a business output',
                'A platform team can receive repeated failure notifications while the business impact remains unclear. The same underlying issue may appear in several downstream jobs. Operators then spend time reconstructing the dependency chain before deciding which output needs attention.',
                'A useful first step is to review one recurring alert and identify its affected output, current freshness, owner, and recovery action. Related notifications can be grouped when they represent the same incident, while changes in severity remain visible.',
            ),
            _section(
                'Use the review to prioritize improvement',
                'A Reliability Office can track recurring incidents, time to a usable output, and operator effort. The service review then connects alert quality to the improvement backlog. The relevant outcome is a team that can recognize and resolve consequential failures with clear evidence.',
            ),
        ], next_step=('article', 'the-value-of-a-quiet-default'),
    ),
    _article(
        16, 'the-human-review-step', 'Human review needs an acceptance standard.',
        'Production AI',
        'A reviewer needs a defined decision and a useful path for corrections.',
        [
            _section(
                'Clarify what approval means',
                'An approval button can conceal several different responsibilities: checking a source, judging a recommendation, or authorizing a change. A production workflow needs to distinguish those decisions and present the evidence relevant to each one. The reviewer also needs enough authority and context to act.',
                'A practical first step is a review rubric for one representative AI result. It states acceptance conditions, common reasons for rejection, and the information required for escalation. Corrections should retain the explanation and return the task to a defined point in the workflow.',
            ),
            _section(
                'Evaluate the whole review path',
                'A production pilot can measure accepted outcomes, correction rates, review time, and unresolved decisions on a representative task set. These measures help the sponsor understand whether the workflow creates useful capacity or shifts effort into a new review queue.',
            ),
        ], next_step=('service', 'production-ai-systems'),
    ),
    _article(
        17, 'migration-as-a-sequence', 'Migration value depends on the cutover.',
        'Reliable data',
        'Parallel systems can preserve risk and cost until consumers move and the old path retires.',
        [
            _section(
                'Measure transitions that change operations',
                'A migration can move code and data while the original platform continues serving the business. Parallel runs may be necessary for validation, but they also preserve duplicate processing and operational effort. A progress report needs to distinguish build completion from a validated consumer cutover.',
                'The first step is a sequence for one critical output: entry conditions, comparison checks, accepting owner, cutover decision, and rollback trigger. The plan also names the dependencies that must move before an obsolete job can be retired.',
            ),
            _section(
                'Make retirement an explicit milestone',
                'A cutover plan can connect architecture and migration choices to these checkpoints. Cost comparisons should include temporary dual operation and identify when that period ends. A savings assumption becomes more credible when retirement is verified and the new output meets its service requirements.',
            ),
        ], next_step=('service', 'data-migration-rescue'),
    ),
    _article(
        18, 'leave-room-for-a-question', 'The scoping question behind a platform project.',
        'Delivery & ownership',
        'A specific business problem gives discovery a useful stopping point.',
        [
            _section(
                'Identify the decision before the delivery plan',
                'A request to modernize a data platform can include cost pressure, missed deadlines, migration risk, or AI readiness. Each problem implies different evidence and ownership. A scoping conversation becomes useful when it identifies which output is affected and what decision the sponsor needs to make.',
                'A practical first step is to record the acknowledged problem, accountable owner, timing, budget process, and next action. The discussion should also establish which access and client participation a bounded investigation would require.',
            ),
            _section(
                'Turn uncertainty into a defined engagement',
                'For a warehouse-efficiency problem, a paid diagnostic can assess a defined workload set and produce a baseline and prioritized plan. The proposal then states deliverables, exclusions, responsibilities, and acceptance. Broader implementation follows the findings and a separate scope decision.',
            ),
        ], next_step=('article', 'a-smaller-first-release'),
    ),
    _article(
        19, 'a-source-is-a-relationship', 'Source ownership belongs in the data contract.',
        'Reliable data',
        'Reliable reporting and AI depend on how source records change, not just how they connect.',
        [
            _section(
                'Explain the behavior behind the schema',
                'A source connection can remain healthy while a business definition changes. Late corrections, deleted records, and shifts in event timing may alter reporting or AI context without breaking ingestion. The receiving team needs a route to the people responsible for those changes.',
                'A useful first step is a source agreement for one consequential dataset. It records ownership, meaning, expected updates, correction behavior, and how downstream teams learn about changes. Representative examples help the source owner and consumers confirm the same interpretation.',
            ),
            _section(
                'Use the agreement to guide the foundation',
                'A data platform plan turns those expectations into data contracts, lineage, quality checks, and migration requirements. Understanding when and why a source changes also gives the team a sounder basis for evaluating refresh frequency and repeated processing.',
            ),
        ], next_step=('article', 'data-with-a-definition'),
    ),
    _article(
        20, 'useful-automation-has-a-receipt', 'Useful automation has a verifiable outcome.',
        'Production AI',
        'A destination record connects an automated action to the business result it claims.',
        [
            _section(
                'Follow the action to its destination',
                'An internal success message may confirm that a request was sent without establishing what exists in the receiving system. A record identifier or destination readback can provide stronger evidence of the completed action. That evidence should remain connected to the original task.',
                'The first step is to inspect one action that changes another system and define the available completion evidence. A missing receipt needs an explicit unresolved state and a reconciliation path. A later retry should consider the possibility that the original action succeeded.',
            ),
            _section(
                'Make evidence part of acceptance',
                'A production pilot can test whether operators can verify results without reconstructing internal logs. Acceptance measures should separate attempts, confirmed outcomes, and unresolved actions. This distinction also makes cost per successful outcome more useful than cost per attempted request.',
            ),
        ], next_step=('article', 'a-useful-stopping-point'),
    ),
    _article(
        21, 'the-value-of-a-quiet-default', 'An operating view should reveal the next decision.',
        'Delivery & ownership',
        'Platform leaders need current impact and ownership alongside technical activity.',
        [
            _section(
                'Prioritize the information that changes action',
                'A service dashboard can show many successful jobs while obscuring the one late output a business team needs. The default view should establish whether critical outputs are usable, which exceptions remain open, and who owns the next decision. Detailed execution history can remain accessible for investigation.',
                'A practical first step is to review the opening view with an operational owner during a real service review. The team can identify which information changes prioritization and which requires repeated explanation.',
            ),
            _section(
                'Connect the view to recurring improvement',
                'A service review uses operating evidence to coordinate incidents, quality, cost, and resource use. The review should lead to an owned action or a clear decision to observe further. A status display becomes valuable when the receiving team can act on what it shows.',
            ),
        ], next_step=('article', 'build-a-place-to-return'),
    ),
    _article(
        22, 'testing-the-uncomfortable-path', 'A platform change needs a practiced recovery path.',
        'Reliable data',
        'Validation should cover partial completion and recovery as well as the expected result.',
        [
            _section(
                'Choose failures with operational consequences',
                'A warehouse optimization or migration can pass an output comparison and still leave operators uncertain after an interruption. Late inputs, partial writes, and missing access reveal whether the operating design is complete. The relevant question is whether the team can restore a usable output without creating duplicate work.',
                'A useful first step is one recovery exercise in a controlled environment using representative data. The team records what the operator sees, which state remains trustworthy, and how the workflow resumes. A rollback plan needs the same level of practical validation.',
            ),
            _section(
                'Include recovery in the investment decision',
                'A release plan can define these acceptance and rollback requirements before implementation. The resulting evidence helps the sponsor compare an efficiency opportunity with the operational effort and risk required to sustain it.',
            ),
        ], next_step=('article', 'migration-as-a-sequence'),
    ),
    _article(
        23, 'context-is-a-working-material', 'AI context needs ownership and a refresh policy.',
        'Production AI',
        'More context can introduce stale assumptions and unnecessary data preparation.',
        [
            _section(
                'Select context for a defined task',
                'An AI workflow may receive broad document and data collections when it only needs evidence for one decision. Historical instructions can conflict with current requirements, and repeated preparation can add work without improving the accepted result. The task owner needs to define which sources are relevant and permitted.',
                'A practical first step is a context inventory for one workflow: source, owner, purpose, access boundary, and update conditions. Current instructions, source facts, assumptions, and historical background should remain distinguishable during review.',
            ),
            _section(
                'Evaluate changes against accepted outcomes',
                'A production pilot can compare context choices on a representative task set while tracking quality, latency, cost, and resource use. Reducing input size is only useful when the workflow retains the evidence needed for accurate, reviewable outcomes.',
            ),
        ], next_step=('article', 'the-work-after-the-demo'),
    ),
    _article(
        24, 'build-a-place-to-return', 'Delivery coordination needs a current decision record.',
        'Delivery & ownership',
        'A shared workspace should preserve ownership and next actions across team boundaries.',
        [
            _section(
                'Make continuation possible',
                'A data program can accumulate documents and updates while its current decision remains difficult to find. This becomes costly when a client team, delivery partner, and specialist work in different rhythms. The shared workspace needs a clear objective, latest accepted result, open dependencies, and next owner.',
                'The first step is one current milestone record linked to its evidence and acceptance conditions. Historical discussion remains useful background, while the current state gives each participant a place to resume.',
            ),
            _section(
                'Tie coordination to an operating outcome',
                'The delivery lead can establish this rhythm for a defined workstream and carry it into service reviews. The measure of useful coordination is whether decisions and accepted changes move forward with clear responsibility.',
            ),
        ], next_step=('service', 'fractional-data-leadership'),
    ),
    _article(
        25, 'measure-the-whole-path', 'A cloud bill is a clue, not a carbon meter.',
        'Warehouse efficiency',
        'Cost, resource use, and emissions estimates answer different questions about a data workload.',
        [
            _section(
                'Start with the change behind the bill',
                'A lower cloud bill is useful financial evidence, but its cause still needs explanation. A pricing change can reduce spend without changing processing. A smaller workload can reduce processing while delivering fewer useful outputs. A warehouse-efficiency investigation asks what changed, which business result remained comparable, and how the result was measured.',
                'For a financial-services or fintech data leader, the initial unit might be a reconciliation output or a reporting cycle. Billing history provides one view. Query execution, compute consumption, storage, workload volume, and delivery timing provide other parts of the operating record.',
            ),
            _section(
                'Keep three measurements separate',
                'The financial comparison records attributable cost and relevant pricing terms. The resource comparison records measures such as bytes scanned, compute or slot time, and storage. The environmental comparison uses available provider-reported emissions estimates with their coverage and methodology stated.',
                'FinOps guidance treats sustainability alongside cost and performance, including situations where those objectives involve tradeoffs. A smaller bill cannot establish an equivalent reduction in emissions. The measurement plan should keep each result in its own unit and explain the relationship the available evidence actually supports.',
                sources=(FINOPS_SUSTAINABILITY,),
            ),
            _section(
                'Understand the reporting boundary',
                'Google Cloud describes Carbon Footprint as an allocation of emissions from shared infrastructure to customer usage. Its methodology distinguishes location-based and market-based estimates and identifies limitations in product coverage and reporting granularity. That boundary matters when interpreting a change to a particular workload.',
                'A team should retain the reporting period, region, covered services, calculation method, and uncertainty with any comparison. A provider estimate does not directly measure the emissions of an individual SQL rewrite. Electricity, carbon emissions, and water are distinct measures; a water claim requires suitable water data.',
                sources=(CARBON_METHODOLOGY,),
            ),
            _section(
                'Compare equivalent business outputs',
                'The first practical comparison holds the required output and service conditions steady while recording demand. A candidate change might reduce repeated transformations or unnecessary refreshes. Validation still needs to cover quality, freshness, latency, retention, and applicable access or residency requirements.',
                'Both totals and use per successful business outcome belong in the review. If demand grows, a more efficient workflow can still consume more resources overall. If more work fails or requires manual repair, a lower cost per attempt can conceal a worse operating result.',
            ),
            _section(
                'Turn evidence into a ranked decision',
                'A useful first step is a baseline for one warehouse and a defined workload set, with a named owner and representative operating period. A Warehouse Cost Diagnostic uses that baseline to rank changes, state effort and savings assumptions, and define how implementation would be measured.',
                'The output is a decision about where to invest first. Implementation and formal carbon assurance require separate scope. Claims about environmental savings remain limited to what the available measurement can establish.',
            ),
        ], next_step=('article', 'sql-techniques-and-the-bottom-line'),
    ),
    _article(
        26, 'a-useful-stopping-point', 'An AI workflow needs a definition of completion.',
        'Production AI',
        'Clear completion and stop conditions make outcomes and operating cost easier to assess.',
        [
            _section(
                'Define the observable finish',
                'A generated draft, a reviewed result, and a verified external update are different outcomes. A production workflow should report the one its business owner actually requested. Without a clear finish, additional attempts can consume resources while leaving the operational task unresolved.',
                'A practical first step is to describe the evidence that establishes completion for one workflow. The team also defines when the workflow stops for missing input, exhausted attempts, denied access, or an unresolved external action. Useful progress and the next required decision should remain available.',
            ),
            _section(
                'Use completion to assess value',
                'A production pilot can evaluate completed tasks, appropriate escalations, unresolved outcomes, and total operating effort. That gives the sponsor a clearer basis for deciding whether to scale, revise, or stop than an activity count alone.',
            ),
        ], next_step=('article', 'ai-workflow-production-evidence'),
    ),
    _article(
        27, 'one-more-point-of-view', 'A shared baseline connects data, FinOps, and delivery.',
        'Delivery & ownership',
        'Different stakeholders can make a coherent decision when their measures refer to the same workload.',
        [
            _section(
                'Bring the buying group to one business output',
                'A warehouse-efficiency decision can involve a Head of Data, a FinOps lead, an operational consumer, and a sustainability specialist. Each sees a different constraint. Engineering may focus on repeated processing, finance on spend, and the consumer on a deadline that cannot slip.',
                'A useful first step is one shared baseline identifying the workload, accountable owner, business output, service requirements, cost, and resource measures. Available emissions evidence can be added with its reporting boundary intact. This gives the participants a common object for discussion without treating their measures as interchangeable.',
            ),
            _section(
                'Agree on the next decision',
                'A Warehouse Cost Diagnostic can turn that baseline into ranked changes and an agreed measurement plan. A delivery partner can contribute a defined implementation workstream once responsibilities and acceptance are established. The decision remains tied to a specific need, a plausible delivery path, and evidence the receiving team can assess.',
            ),
        ], next_step=('service', 'warehouse-cost-diagnostic'),
    ),
    _article(
        28, 'pomodoro-for-ai-agents', 'Pomodoro for AI agents: fire it off, then check it.',
        'Production AI',
        'My idea for multitasking with AI: set a timer, give an agent a job, and come back to check its work.',
        [
            _section(
                'A tomato timer, but make it AI',
                "Here's my pitch: Pomodoro timers for AI agent workflows. Set a timer, fire off a task, and go focus on something else while the agent works. Then come back and check it. You heard it here first, folks.",
                "I'm interested in the gap between handing an agent a task and getting something useful back. If a workflow takes a few minutes, I don't want watching it run to become a task of its own. A timer gives me a point to return to it, so I can put my attention somewhere else in the meantime.",
            ),
            _section(
                'Give it a job before starting the clock',
                "I'd start with one clear assignment. Something like: review these pipeline logs, explain the likely cause of the failure, and show me the evidence. Don't change anything yet. That gives the agent a specific output to return and gives me something concrete to review.",
                "Then I'd set a timer for, say, 25 minutes and work on something independent, like drafting a design note. The exact duration is adjustable. The useful part is choosing a task I can focus on without needing the agent's answer halfway through.",
                "This is also where I'd resist launching six more agents just because I can. Every result needs some attention when it comes back. One agent task and one human task seem like a good place to start.",
            ),
            _section(
                'The timer is a reminder, not a finish line',
                "One small catch: setting a timer doesn't make an agent finish on schedule. When it rings, the workflow might be done, still running, or waiting for an answer. A completion notification can tell me the result is ready; the timer is my reminder to check in if I haven't heard anything.",
                "And by 'check it,' I mean actually open the result. Does it answer the question? Does the evidence support the explanation? Is there something I need to correct? A finished run and a finished job aren't always the same thing.",
                "If it's still working, I'd look at its progress before giving it more time. If it's stuck, I'd answer the question or narrow the assignment. Then I can decide whether another focus block makes sense.",
            ),
            _section(
                'Give the timer its own status workflow',
                "I'd take this a step further with a secondary workflow forked from the main app and synced with the timer. Its job would be to send me a status report at each timer gate: what's finished, what's still running, what's blocked, and whether it needs anything from me.",
                "For that to be useful, the reporting workflow needs access to the main task's current status and outputs. A copy of the original conversation would go stale as the work progresses. I'd want each report to link to the latest result, say when the status was checked, and flag anything it couldn't verify.",
                "The timer would trigger the check-in, and the secondary workflow would turn that check into a short update. I could read it, make any needed decision, and start the next block. If the main task finishes early or hits a blocker that needs me, I'd want that notification right away instead of waiting for the next gate.",
                "That's the setup I'd like to try: the main workflow does the work, and the secondary workflow keeps me informed on the timer's rhythm. The timer alone doesn't create that connection; the app needs a way to schedule the checks and deliver the reports.",
            ),
            _section(
                'Does it buy back attention?',
                "That's what I'd want to find out. Did I get a useful stretch of focused work? Was the agent's output usable? How much time did I spend checking and fixing it? Those answers matter more to me than how many workflows were running at once.",
                "It's a small experiment: hand off a clear task, set a timer, focus elsewhere, and come back with enough attention to review the result. Take a break, then decide what's next. The tomato now has a delegation job.",
            ),
        ], next_step=('article', 'a-useful-stopping-point'),
    ),
    _article(
        29, 'sql-techniques-and-the-bottom-line', 'SQL and the bottom line: when optimization pays.',
        'Warehouse efficiency',
        'The financial trade-offs behind scans, joins, indexes, and incremental models—and how to tell whether the savings justify the work.',
        [
            _section(
                'Every query has an operating cost',
                'A query that finishes in thirty seconds instead of three minutes is a technical improvement. Its financial value depends on what happens next: a smaller bill, room for more customers on the same infrastructure, an earlier business decision, or less time spent fixing failed jobs.',
                'SQL choices distribute costs across compute, storage, engineering, and operations. Reading less data can lower recurring charges. Saving an intermediate result adds storage and refresh work. An incremental model can reduce daily processing while making corrections harder. The useful question is which choice delivers the required business result at the lowest sustainable total cost.',
            ),
            _section(
                'Start with what the platform actually bills',
                'BigQuery on-demand query pricing is based on data processed; capacity pricing is based on allocated compute capacity over time. Reducing a scan can therefore have a different financial effect in each model. Under an existing capacity commitment, a faster query may initially create headroom while the committed bill stays the same.',
                'Snowflake virtual warehouse charges depend on warehouse size, cluster count, and running time, with a sixty-second minimum when compute starts and per-second billing afterward. A query finishing sooner only reduces that compute charge if it changes the billed resources or running time. Other queries may keep the warehouse busy.',
                'The business case should identify the mechanism that turns efficiency into money: fewer billable bytes, less paid runtime, lower autoscaling demand, or a future capacity purchase avoided. Capacity released and cash saved belong on separate lines.',
                sources=(
                    {'title': 'Google Cloud: BigQuery slots and pricing models', 'url': 'https://docs.cloud.google.com/bigquery/docs/slots'},
                    {'title': 'Snowflake: warehouse billing considerations', 'url': 'https://docs.snowflake.com/en/user-guide/warehouses-considerations'},
                ),
            ),
            _section(
                'Scan less before building more',
                'Selecting only required columns and filtering on the partition column can reduce data read in BigQuery. Adding LIMIT to SELECT * does not provide the same scan reduction. These are useful early candidates because a small SQL change may remove work from every execution.',
                'The trade-off is completeness. A narrow date filter that excludes a late settlement or corrected transaction can make a report cheaper and wrong. Define the required reporting period and correction window, then check the query plan and billed bytes. An inexpensive rewrite earns its value through repeated use and equivalent results.',
                sources=(BIGQUERY_COMPUTE,),
            ),
            _section(
                'Fix joins before paying to hide their effects',
                'A join between two datasets with multiple rows per customer can multiply records. Adding DISTINCT afterward may remove some duplicates while leaving inflated totals or unnecessary processing. Establish what one row represents on each side, validate key uniqueness, and aggregate before joining only when that preserves the intended calculation.',
                'The financial benefit has two parts: less processing and less downstream reconciliation. The cost is the time needed to establish the correct business definition. For a revenue or settlement report, that investigation can matter more than shaving another second from execution.',
                sources=(BIGQUERY_COMPUTE,),
            ),
            _section(
                'Materialize when reuse covers the carrying cost',
                'A stored summary or materialized view can avoid recalculating the same expensive aggregation for multiple consumers. BigQuery materialized views carry query, refresh, and storage costs. Their supported SQL and refresh behavior also affect whether they fit a workload.',
                'Compare the repeated computation avoided with the added refresh, storage, and maintenance expense. A heavily reused daily summary may justify that trade. A rarely opened report may cost more to maintain than to calculate when someone needs it. Define freshness and access requirements before creating another copy of business data.',
                sources=({'title': 'Google Cloud: materialized views and their costs', 'url': 'https://docs.cloud.google.com/bigquery/docs/materialized-views-intro'},),
            ),
            _section(
                'Incremental models buy efficiency with operational responsibility',
                'An incremental SQL model processes a selected set of new or changed records instead of rebuilding the entire output each time. In dbt, the filtering logic, strategy, and unique key determine which records are processed and how existing rows are updated. Changes to transformation logic can require rebuilding historical results.',
                'That can be an attractive exchange for a large history with a small daily change set. The engineering budget must also cover late arrivals, corrections, deletions, duplicate prevention, and recovery. A three-day lookback is inadequate if a material correction can arrive weeks later and there is no separate repair path.',
                'Compare normal runs plus expected backfills, periodic rebuilds, and support time against the full-refresh baseline. A small table that rebuilds cheaply may not justify the extra moving parts.',
                sources=({'title': 'dbt: configuring incremental models', 'url': 'https://docs.getdbt.com/docs/build/incremental-models'},),
            ),
            _section(
                'Indexes and approximation each have a price',
                'In PostgreSQL, an index can accelerate selective lookups and joins, but the database must maintain it as data changes. That adds write overhead, alongside the space occupied by the index. Measure the read benefit against write performance and storage. Indexing every plausible column can move the cost into transaction processing.',
                'Approximate aggregation makes a different exchange. BigQuery approximate functions can reduce memory use and processing time while introducing statistical uncertainty. An exploratory audience estimate may tolerate that uncertainty; an exact reconciliation requirement does not. The workload owner must accept the error tolerance before estimated counts replace exact ones.',
                sources=(
                    {'title': 'PostgreSQL: indexes and maintenance overhead', 'url': 'https://www.postgresql.org/docs/current/indexes-intro.html'},
                    {'title': 'Google Cloud: approximate aggregate functions', 'url': 'https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/approximate_aggregate_functions'},
                ),
            ),
            _section(
                'Put the proposal through a payback calculation',
                'Consider an illustrative workload running 1,000 times per month. Assume its billable scan falls from 2 TiB to 0.5 TiB per run and use a hypothetical effective rate of $5 per TiB. These are planning assumptions, not a provider price quote or a client result. Gross monthly compute savings would be 1,000 × (2 − 0.5) × $5 = $7,500.',
                'Now assume $600 per month in additional storage and refresh charges, plus four hours of monthly upkeep valued at a loaded engineering rate of $150 per hour. Net monthly economic benefit is $7,500 − $600 − $600 = $6,300. If implementation and validation take forty hours at that rate, the $6,000 investment has a simple payback of about 0.95 months after the change is operating.',
                'That estimate assumes stable volume, equivalent outputs, no additional incident costs, and fully avoidable scan charges. At half the execution volume, with the same added costs, monthly benefit falls to $2,550 and payback rises to about 2.35 months. Under a fixed commitment with no bill reduction, the immediate cash-savings case must be recalculated.',
                'The distinction matters to the bottom line. In the original scenario, the provider bill falls by $6,900 per month before labor. Valuing existing staff time makes the investment comparison more realistic, but does not mean payroll changes. Track cash expenditure, engineering capacity, and avoided future spend separately; do not count the same benefit twice.',
            ),
            _section(
                'Choose the next change by business value',
                'Rank candidates by avoidable recurring cost, execution frequency, implementation effort, and operational risk. Compare representative workloads, including peak periods and corrections, and keep output quality and freshness constant. Record retries, failed runs, and manual repair alongside compute and storage. Cost per successful reporting cycle is more useful than cost per query attempt.',
                'Lower recurring expense can improve operating profit if other factors stay constant. A gross-margin improvement also depends on whether that expense is classified as cost of revenue. Faster reports may have business value, but a revenue claim needs evidence connecting the earlier answer to a changed decision or customer outcome.',
                'Start with one recurring workload whose owner, bill, and required output are clear. A Warehouse Cost Diagnostic can turn that evidence into ranked SQL improvements, a payback estimate, and a validation plan. The strongest proposal makes the financial benefit and the ongoing responsibility equally visible.',
            ),
        ], next_step=('service', 'warehouse-cost-diagnostic'),
    ),
    _article(
        30, 'nothing-wasted', 'Nothing Wasted',
        'Personal reflection',
        'On a lifelong connection to the environment, a career in data, and the cost of compute.',
        [
            _section(
                "Then",
                "I was a tree-hugging, free-hugs-giving hippie before I became a data engineer. As a child and teenager, I felt deeply connected to the earth and her oceans; I was most comfortable running barefoot through dirt and sand if I wasn’t launching myself via cannonball, back dives, or jackknives into our pool.",
                "There’s even a photo of me swimming a little too far out into the Hawaiian waters to pluck a trash bag out of the ocean in 2014.",
                "In high school, AP environmental science was one of my favorite classes. My teacher, Mrs. Johnson, was the first to introduce me to what a warming planet could look like—so I volunteered quarterly for beach cleanups and attended green club meetings when ASB & leadership responsibilities weren’t taking over my lunch hour. When I turned 18, I registered to vote as a proud member of the Green Party and never looked back.",
                "As I’ve come to learn, being born in the mid-90s means I had a childhood without technology, which meant I played outdoors (possibly too much sometimes) when it mattered. However, like many others, I came of age during the fall of Sun Microsystems and the rise of Google, YouTube, and Facebook. We experienced pure magic, then witnessed its transition into a net negative for society, and healed from the fallout before anyone else.",
                "I say this because, throughout my save-the-turtles and climate-change-focused youth, growing up in Silicon Valley, technology was always an underpinning that piqued my curiosity and sparked my imagination. It led me to major in Operations and Technology Management and helped shape my early career, when I started as a Junior Business Intelligence Analyst writing so much SQL that I began to dream about it. To this day, I still write SQL in my sleep sometimes—ruminating on the differences between LEFT and RIGHT JOINs and lately the cost of compute.",
            ),
            _section(
                "Now",
                "I know I can’t take moral responsibility for the environmental impact of data centers and AI. But knowing what is happening, let alone why, is a cold, hard, uncomfortable truth that has made me take a second look at my career. I’ve spent the last decade working on everything from curating dashboards to building API integrations, as well as analyzing data warehouses and how they can directly impact a company’s bottom line when SQL is written one way versus another—including calculating the carbon footprint of a query.",
                "It’s safe to say that the impact of AI and data centers on our environment has me existentially concerned—to the extent that I’ve seriously discussed leaving the tech industry altogether with my family and rejoining the ranks as a barista slinging tea, as I did in high school at Teavana, or as a prep cook chopping vegetables and ripping up kale at Que Seraw Seraw throughout college.",
                Markup("The scale is hard to ignore. The International Energy Agency estimates that data centers used 485 terawatt-hours of electricity worldwide in 2025 and projects that figure will roughly double by 2030. AI is one driver of that growth. <a href=\"https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary\">Source: IEA, Key Questions on Energy and AI</a>."),
                "I wrote this on the morning of November 4, 2026, the day the American people showed up to kick evil in the face—to put it as mildly as I can.",
            ),
            _section(
                "SQL is part of the problem",
                Markup("Here’s what many executives—and even data professionals—miss: <strong>SQL is part of the problem.</strong> AI is trained on massive datasets, but how do you think those datasets became usable?"),
                "Cloud platforms like GCP, AWS, and Snowflake have made the compute behind data warehousing easier to access, and easier to overlook. The result is that companies can continue to absorb painfully high data-warehousing costs (& now painfully high AI “usage” costs), while growing demand puts pressure on energy infrastructure and drives calls for more data centers—a band-aid fix and a tragedy-of-the-commons approach, and our earth is suffering because of it.",
                Markup("What gets me the most: we can reduce some of this unnecessary work by teaching people to write more efficient SQL! Selecting only the columns we need, avoiding repeated work, and examining query plans are places to start. The details depend on the platform and workload; <a href=\"https://docs.cloud.google.com/bigquery/docs/best-practices-performance-compute\">Google’s BigQuery guidance</a> offers examples but is only just the beginning."),
            ),
        ], next_step=('article', 'measure-the-whole-path'),
    ),
    _article(
        31, 'audit-agent-proof-of-concept', 'Designing an audit agent for reviewable work',
        'Case study',
        'How I approached an audit-agent proof of concept for a client, with clear steps, context, and a handoff for further work.',
        [
            _section(
                'The problem',
                'An on-call workflow needs more than an stateless agentic system that triaged and investigated the issues before reporting the answer in slack. The people reviewing it need to understand what happened, what information informed a decision, and where the work goes next. An AI-assisted workflow has to make that context available instead of leaving it inside a transient conversation.',
                'To solve for this during an engagement, I designed an audit-agent proof of concept to explore how an agent-enabled workflow could make decisions, evidence, and handoffs easier to trace.',
            ),
            _section(
                'The design',
                'I separated the coordination of workflow steps from the audit context those steps need. The orchestration could direct the work while the context preserved information for later review. That separation made the responsibility of each part easier to describe and gave the handoff a defined place in the design. Agents logged idempotent events from start-to-finish in a snowflake table; and a great side-effect of this is it also exposed operational gaps in the initial process helping self-heal while we were developing the proof of concept.',
                'The practical question was not just whether an agent could complete a task. It was whether someone could follow the work and understand the evidence and decisions associated with it without getting stuck.',
            ),
            _section(
                'What this work shows',
                'This was a proof of concept, not a production deployment. It is an example of a hybrid agentic system and how I approach developing an AI workflow: start with the work a person needs to review, make the relevant context explicit, and identify what still needs to be resolved before an operating team takes responsibility.',
            ),
        ], next_step=('article', 'ai-workflow-production-evidence'),
    ),
    _article(
        32, 'ai-workflow-production-evidence', 'What evidence does an AI workflow need before production?',
        'Production AI',
        'A practical way to review an AI workflow for ownership, evaluation, access, recovery, and operational readiness.',
        [
            _section(
                'The answer starts with one workflow',
                'Before an AI workflow goes into production, its owner needs evidence that it performs its intended work within agreed limits, that its access and actions are controlled, and that people can detect, understand, and recover from failures. A successful demo is useful, but it does not answer those operating questions by itself.',
                'Start with one workflow and the decision it supports. Name the owner, the people affected, the expected output, and what a wrong or missing result would cost. The evidence should help those people decide whether to release, revise, or stop.',
            ),
            _section(
                'Use a concrete example',
                'Consider an illustrative assistant that prepares a draft for an operations reviewer. It reads approved records, summarizes relevant evidence, and proposes a next step. A person reviews the draft before any external action. This is an example, not a description of a client system.',
                'Agree on which records the assistant can read and whether it can write, send, or change anything. Define what requires human approval. Then identify where its inputs come from, how fresh they must be, and who owns corrections when source data is incomplete.',
            ),
            _section(
                'Show the evaluation and its limits',
                'Build a representative set of cases with expected outcomes, including missing records, conflicting information, unusual inputs, and cases where the right answer is to stop. A domain owner should review the outputs. Record the test set, results, known gaps, and acceptance criteria; a single accuracy percentage will not explain which errors matter.',
                'Measure latency and cost against the needs of the workflow as well. Set explicit limits for what is acceptable, and revisit the evaluation when the inputs, model, instructions, or permitted actions change.',
            ),
            _section(
                'Make the work recoverable',
                'An operator needs to see the status of a run, the relevant inputs and outputs, the decisions made, and any human handoff. Decide which context must persist and how long it should be retained, within the organization’s access and retention rules. Avoid storing sensitive material just because it might be useful later.',
                'Test what happens when a dependency fails, a response arrives late, or a run stops halfway through. Define whether to retry, resume, escalate, or stop, and who makes that decision. Repeated actions must not silently create duplicate effects. A runbook should give an operator a practical way to recognize and handle each consequential failure.',
            ),
            _section(
                'Make a release decision',
                'Bring the business owner, engineering owner, and relevant risk or operations reviewers together around the evidence. For each gap, record the consequence, an owner, and the next action. Some gaps must be addressed before release; others need investigation or may be acceptable for a limited use. The decision and its conditions should be explicit.',
                'The goal is not to make a checklist produce a universal readiness score. It is to make the remaining risks visible to the people who can decide what to do with them, and to leave the team with an operating responsibility after launch.',
            ),
        ], next_step=('download', 'downloads/data-ai-production-readiness-scorecard.pdf'),
    ),
    _article(
        33, 'the-cost-of-trusting-the-data', 'The Cost of Trusting the Data',
        'Reliable data',
        'On hard-coded NULLs, AI-driven efficiency, and the rising cost of trusting what engineering produces.',
        [
            _section(
                None,
                "The last time I sat and cried in the DMV parking lot, I was 16 and had just failed my driver's license test. Yesterday, it was because I saw hard-coded NULLs in a SQL query (and it wasn't even PII).",
                Markup(
                    'In a January 2025 survey of 100 U.S. C-suite and business leaders at organizations '
                    'with $1 billion or more in annual revenue, 85% named data quality '
                    'as one of their top three anticipated challenges for generative AI that year. '
                    '<a href="https://kpmg.com/us/en/media/news/kpmg-ai-quarterly-pulse-survey.html">'
                    'KPMG’s Q4 2024 AI Quarterly Pulse Survey</a>.'
                ),
                'Interesting, considering some large companies are gutting their data teams.',
                "Over the course of my career, I've seen far too many haphazardly written SQL anti-patterns propping up critical business operations. Subsequently, I have spent a great deal of time applying conditioner, detangling those messy knots and working with the business to recapture the context... I digress.",
                'But now... omg. What were once pockets of technical debt are becoming data quality fatbergs through the indiscriminate use of AI.',
                'And herein lies the productivity paradox: we reduce engineering headcount in the name of AI-driven efficiency, then ask the remaining engineers to produce more with AI, inadvertently accelerating the proliferation of the very problems executives are concerned about.',
                "In the pursuit of reducing the cost of engineering, we're inadvertently increasing the cost of trusting what engineering produces. The negative flywheel continues.",
                'A seemingly innocuous hard-coded NULL raises a larger philosophical question, not unlike that of the proverbial tree falling in a forest with no one around to hear it.',
                'If critical information is missing from a report and no one notices, is the report accurate — or has its inaccuracy simply gone undetected?',
            ),
        ], next_step=('article', 'a-dashboard-needs-a-decision'),
    ),
]

ARTICLES_BY_SLUG = {article['slug']: article for article in ARTICLES}
FEATURED_ARTICLES = [
    ('When reporting takes too much work', ARTICLES_BY_SLUG['a-dashboard-needs-a-decision']),
    ('Before you release an AI workflow', ARTICLES_BY_SLUG['ai-workflow-production-evidence']),
    ('When your warehouse bill keeps rising', ARTICLES_BY_SLUG['sql-techniques-and-the-bottom-line']),
    ('Why I care about the cost of compute', ARTICLES_BY_SLUG['nothing-wasted']),
]
