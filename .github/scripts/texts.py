# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""Every text the trusted side writes into a pull request's check, in the city's language.

The city's language is `lang` in 4dcitygml.json (the report reads it from the inspection).
Residents read the city's language only; English is the text for `en` and for a language
this table does not carry.
"""
from operator_explanation import FIELDS

STATUSES = ('pass', 'warn', 'fail', 'error', 'na', 'pending')


def labels(*names):
    return dict(zip(FIELDS, names))


def statuses(*names):
    return dict(zip(STATUSES, names))


TEXT = {
 'ja': {
        'check_current': '最新の CI 報告があります', 'check_fix': '修正が必要です', 'check_system': 'システムの失敗',
        'check_workflow_change': 'workflow の変更：都市の人の確認待ち', 'check_waiting': '最新の CI 報告を待っています',
        'check_copy': 'issue のチェックを通過した提案のとおりです', 'check_not_copy': 'issue のチェックを通過した提案と異なります',
        'reset_closed': '🧹 **練習データのリセット**：この練習リポジトリは初期状態へ戻されたため、この提案をクローズしました。作業に問題があったわけではありません。いつでもまた練習してください。',
        'heading': 'CI が生成した確認用報告', 'labels': labels('変更', '根拠', 'チェック', '影響', '推奨'),
        'source': 'プルリクエストに書かれた根拠・説明（内容の裏付けを機械が保証するものではありません）：\n',
        'impact': '変更ファイル数：{n}。マージ後の変更は次回の配布対象です。現在の安定版は自動で差し替わりません。\n',
        'pass': '機械チェックは完了しました。都市の人はこの共通報告と比較表示を確認し、採用してよければ GitHub の Approve で承認してください。必要人数はリポジトリの現在の設定に従います。',
        'fix': '要修正の項目と各チェックの詳細を直す必要があります。提案の場合は、提案者が提案をもう一度送ります。都市自身のプルリクエストの場合は、そのブランチにコミットを追加してください。都市の人への OK の依頼はまだ行いません。',
        'system': 'チェックまたは報告の生成・配信が完了していません。データ不備とは区別し、失敗した処理を再実行してください。人手で結果を補って承認へ進めません。',
        'missing': '変更説明を生成できませんでした。', 'plain': 'データ変更以外の提案です。変更ファイル：\n',
        'bulk': '一括処理・対象範囲の再現検査を伴う提案です。来歴と再現結果：\n',
        'limited': '\n（表示を省略しています。完全な結果はこの CI 実行の artifact を確認してください。）',
        'human': '\n人による確認事項：根拠と変更の整合、比較表示、例外ラベルの意図。不明点だけ補足・照会してください。',
        'lifecycle': '旧・新建物の対応は申告された関係です。CI は ID と記録の整合を検査します。実際に一つの建て替え・分割・統合であることは、都市が根拠と比較表示で判断してください。',
        'advisory': '\n助言（⚠️）の項目があります。比較表示とあわせて確認してください。これらはマージを止めません。',
        'statuses': statuses('合格', '警告', '要修正', 'システムエラー', '対象外', '未完了')},
 'en': {
        'check_current': 'Current CI report available', 'check_fix': 'Fix needed', 'check_system': 'System failure',
        'check_workflow_change': "Workflow change: the city's people review it", 'check_waiting': 'Waiting for current CI report',
        'check_copy': "Published copy of the proposal the issue's run passed", 'check_not_copy': "Not the proposal the issue's run passed",
        'reset_closed': '🧹 **Practice reset**: this practice repository has been returned to its pristine state, so this open proposal has been closed. Nothing is wrong with your work: feel free to practice again anytime.',
        'heading': 'CI-generated review report', 'labels': labels('Change', 'Evidence', 'Checks', 'Impact', 'Recommendation'),
        'source': 'Evidence and explanation written in the pull request (not independently verified by CI):\n',
        'impact': 'Changed files: {n}. Merged changes enter a future release; the current stable release is not replaced automatically.\n',
        'pass': "Mechanical checks completed. The city's people read this shared report and comparisons, then use GitHub Approve if the proposal should be adopted. The required count follows current repository settings.",
        'fix': "The failed items and the details of each check have to be put right. A proposer sends the proposal again; for a pull request of the city's own, add a commit to its branch. The city's people are not asked for an OK yet.",
        'system': 'Inspection or report generation/delivery is incomplete. Retry the failed process; do not substitute a human-written result to proceed.',
        'missing': 'Change explanation could not be generated.', 'plain': 'Non-data proposal. Changed files:\n',
        'bulk': 'Reproducible bulk/scope proposal. Provenance and reproduction results:\n',
        'limited': '\n(Display shortened. Read the complete artifact from this CI run.)',
        'human': '\nHuman attention: consistency of evidence and change, comparison views, and the intent of exception labels. Add notes or questions only where needed.',
        'lifecycle': 'The old/new relationship is declared evidence. CI checks ID and record consistency. The city must judge whether this is one real-world rebuild, split or merge using evidence and comparison views.',
        'advisory': '\nThere are advisory findings (⚠️). Review them with the comparison views; they do not block the merge.',
        'statuses': statuses('Pass', 'Warning', 'Needs a fix', 'System error', 'Not applicable', 'Incomplete')},
 'de': {
        'check_current': 'Aktueller CI-Bericht vorhanden', 'check_fix': 'Korrektur nötig', 'check_system': 'Systemfehler',
        'check_workflow_change': 'Workflow-Änderung: Prüfung durch die Personen der Stadt', 'check_waiting': 'Warten auf aktuellen CI-Bericht',
        'check_copy': 'Entspricht dem Vorschlag, den die Prüfung im Issue bestanden hat', 'check_not_copy': 'Entspricht nicht dem Vorschlag, den die Prüfung im Issue bestanden hat',
        'reset_closed': '🧹 **Übungs-Reset**: Dieses Übungs-Repository wurde in seinen Ausgangszustand zurückgesetzt, daher wurde dieser offene Vorschlag geschlossen. An Ihrer Arbeit ist nichts falsch: Sie können jederzeit wieder üben.',
        'heading': 'Automatisch erstellter Prüfbericht', 'labels': labels('Änderung', 'Belege', 'Prüfungen', 'Auswirkungen', 'Empfehlung'),
        'source': 'Im Pull Request genannte Belege und Erläuterung (nicht unabhängig durch CI bestätigt):\n',
        'impact': 'Geänderte Dateien: {n}. Übernommene Änderungen werden mit einer künftigen Version verteilt; die bestehende stabile Version bleibt bestehen.\n',
        'pass': 'Die automatischen Prüfungen sind abgeschlossen. Die Personen der Stadt lesen denselben Bericht und die Vergleiche und stimmen mit GitHub Approve zu. Die erforderliche Anzahl richtet sich nach den aktuellen Repository-Regeln.',
        'fix': 'Die fehlgeschlagenen Punkte und die Einzelheiten jeder Prüfung müssen behoben werden. Bei einem Vorschlag sendet der Vorschlagende ihn erneut; bei einem eigenen Pull Request der Stadt fügen Sie dem Branch einen Commit hinzu. Die Personen der Stadt werden noch nicht um ein OK gebeten.',
        'system': 'Prüfung oder Berichtserstellung/-veröffentlichung ist unvollständig. Den fehlgeschlagenen Prozess erneut ausführen; kein manuelles Ergebnis als Ersatz verwenden.',
        'missing': 'Die Änderungsbeschreibung konnte nicht erstellt werden.', 'plain': 'Vorschlag ohne Datenänderung. Geänderte Dateien:\n',
        'bulk': 'Reproduzierbarer Sammelvorschlag. Herkunft und Reproduktionsprüfung:\n',
        'limited': '\n(Anzeige gekürzt. Vollständige Ergebnisse im Artefakt dieses CI-Laufs.)',
        'human': '\nVon Menschen zu prüfen: Übereinstimmung von Belegen und Änderung, Vergleichsansichten und Ausnahmelabel. Nur offene Punkte ergänzen oder erfragen.',
        'lifecycle': 'Die Beziehung zwischen alten und neuen Gebäuden ist eine Angabe der einreichenden Person. CI prüft IDs und Aufzeichnungen. Die Stadt beurteilt anhand von Belegen und Vergleichen, ob ein tatsächlicher Neubau-, Teilungs- oder Zusammenlegungsvorgang vorliegt.',
        'advisory': '\nEs gibt Hinweise (⚠️). Bitte zusammen mit den Vergleichsansichten prüfen; sie blockieren den Merge nicht.',
        'statuses': statuses('Bestanden', 'Warnung', 'Korrektur nötig', 'Systemfehler', 'Nicht anwendbar', 'Unvollständig')}}


def language(code):
    """The text table of a language code such as `ja`, `de-DE` or `en`."""
    return TEXT.get(str(code or 'en').split('-')[0], TEXT['en'])
