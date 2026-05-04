class ReportService:
    def generate_report(self, raw_notes: str) -> str:
        cleaned_notes = " ".join(raw_notes.strip().split())
        if not cleaned_notes:
            return "Nessuna nota tecnica disponibile per generare il report."

        return (
            "Report tecnico di intervento\n\n"
            "Sintesi attività:\n"
            f"- Il tecnico ha analizzato le seguenti evidenze operative: {cleaned_notes}.\n\n"
            "Esito:\n"
            "- Le verifiche sono state documentate e le attività svolte sono pronte per revisione interna.\n\n"
            "Prossimi passi consigliati:\n"
            "- Confermare con il cliente l'esito dell'intervento.\n"
            "- Aggiornare lo storico macchina con eventuali osservazioni aggiuntive."
        )
