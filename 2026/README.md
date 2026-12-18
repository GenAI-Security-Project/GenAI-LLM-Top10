# OWASP Top 10 for LLM Applications 2026

* **Status:** Published
* **Release date:** August 4, 2026
* **Official publication:** [Get the OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)

The files in [`final/`](./final/) are the canonical Markdown source for the published 2026 release. Files under [`working/`](./working/) record the completed community process and retain the pre-renumbering drafts, candidate entries, polling tools, and contribution instructions used during the release cycle.

## Scope: embodied AI and physical actuation

When an LLM application can influence physical equipment (for example, through a robotics or industrial-control tool), assess the originating LLM failure under the applicable entry, such as [LLM01:2026 Prompt Injection](./final/LLM01_PromptInjection.md) or [LLM03:2026 Excessive Agency](./final/LLM03_ExcessiveAgency.md). Also consult the [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/top-10-for-agentic-applications-2026/) where autonomous actions are involved. A physical consequence requires additional domain-specific hazard analysis, functional safety and operational technology security assessment. For operational technology security guidance, see [NIST SP 800-82 Rev. 3](https://doi.org/10.6028/NIST.SP.800-82r3).

## Final List

| Entry | Source |
|---|---|
| LLM01:2026 Prompt Injection | [`LLM01_PromptInjection.md`](./final/LLM01_PromptInjection.md) |
| LLM02:2026 Sensitive Information Disclosure | [`LLM02_SensitiveInformationDisclosure.md`](./final/LLM02_SensitiveInformationDisclosure.md) |
| LLM03:2026 Excessive Agency | [`LLM03_ExcessiveAgency.md`](./final/LLM03_ExcessiveAgency.md) |
| LLM04:2026 Supply Chain | [`LLM04_SupplyChain.md`](./final/LLM04_SupplyChain.md) |
| LLM05:2026 Data and Model Poisoning | [`LLM05_DataModelPoisoning.md`](./final/LLM05_DataModelPoisoning.md) |
| LLM06:2026 Unbounded Consumption | [`LLM06_UnboundedConsumption.md`](./final/LLM06_UnboundedConsumption.md) |
| LLM07:2026 Misinformation | [`LLM07_Misinformation.md`](./final/LLM07_Misinformation.md) |
| LLM08:2026 Hidden Context Exposure | [`LLM08_HiddenContextExposure.md`](./final/LLM08_HiddenContextExposure.md) |
| LLM09:2026 Vector and Embedding Weaknesses | [`LLM09_VectorAndEmbeddingWeaknesses.md`](./final/LLM09_VectorAndEmbeddingWeaknesses.md) |
| LLM10:2026 Improper Output Handling | [`LLM10_ImproperOutputHandling.md`](./final/LLM10_ImproperOutputHandling.md) |

The release also includes [related framework mappings](./final/Appendix_A_Related_Framework_Mappings.md) (with machine-readable versions under [`final/mappings/`](./final/mappings/)), an [application architecture and threat modeling appendix](./final/Appendix_B_LLM_Application_Architecture_and_Threat_Modeling.md), a [consolidated references file](./final/references.md), and publication figures under [`final/report/images/`](./final/report/images/).

## Corrections and Feedback

* [Report a specific error or publication mismatch](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/issues/new?template=release-errata.yml)
* [Submit broader release feedback](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/issues/new?template=release-feedback.yml)

Changes to the canonical source must be submitted through a pull request and follow the repository's review and branch-protection requirements.
