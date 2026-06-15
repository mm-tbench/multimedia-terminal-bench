# Noise-Augmentation Board

Tracking the `-noise_weak` / `-noise_strong` build-out across the 105 source tasks.
One parallel session per source task. Claim a row (set `owner` + status `in-progress`)
before starting; see `docs/noise-augmentation-playbook.md`.

Status values: `pending` · `in-progress` · `PR` · `merged`. The `suggested noise` is a
starting point from the taxonomy — the session picks the scenario-appropriate final noise.

| source task | modality | family | suggested noise | weak | strong | owner |
|---|---|---|---|---|---|---|
| 2-speaker-diarized-transcript-from-podcast-audio | audio | audio_production | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| accessibility-sync-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| adr-edit-detection | audio | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| animation-narration-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| articulation-deviation-detection | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| audience-ringtone-detection | audio | dataset_annotation | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| audio-visual-dub-detection | audio+video | media_qa | resolution-drop (video; lip detail lost) | validated(audit) | validated(audit) | pilot | 
| av-desync-detection | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| av-desync-offset-repair | video+audio | audio_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| av-identity-leak-detect | video+audio | compliance | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| av-privacy-exposure | video+audio | compliance | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| b-roll-pool-assignment | video+audio | clip_retrieval | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| batch-media-qc-audit | audio+video+image | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| birthday-money-shot | video+audio | personal_workflow | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| blind-audition-match | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| blood-test-pdfs-to-csv | document | document_extraction | resolution-drop / bitrate-crush | pending | pending |  |
| boss-cooldown-cheat-audit | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| broadcast-package-edit | video+audio+image | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| bug-repro-claim-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| call-center-disclosure-audit | video+audio | compliance | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| caption-nonspeech-enrichment | audio+text | captioning | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| caption-speech-mismatch | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| chapter-repair | video+audio | clip_retrieval | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| code-review-comment-attribution | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| comping-chord-substitution | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| constant-hum-attenuation | audio | media_production | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| constant-offset-srt | video+audio | captioning | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| cooking-instruction-alignment | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| coop-voice-callout-audit | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| creator-voiceover-lipsync-mismatch | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| crm-compliance-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| cross-channel-privacy-leak | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| cursor-deictic-thumbnails | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| dead-air-removal | audio | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| debate-attribution | video+audio | speaker_attribution | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| deictic-ui-reference | video+audio | personal_workflow | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| delivery-clip-defect-triage | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| design-review-approval-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| design-review-version-approval | video+audio | meeting_comprehension | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| dialogue-exchange-match | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| dub-speaker-mismatch | audio+video | av_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| emotional-arc-match | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| external-mic-sync-repair | video+audio | audio_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| fugal-subject-entry-labeling | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| game-alert-mismatch | video+audio | gameplay_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| game-outcome-qa | audio+video | av_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| interview-music-ducking-audit | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| interview-srt-refine | video+audio | captioning | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| invoice-estimate-pdfs-to-xlsx | document | document_extraction | resolution-drop / bitrate-crush | pending | pending |  |
| lecture-demo-clip-extract | video+audio | long_form_clip_extract | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| lecturer-visual-term-ref | video+audio | lecture_understanding | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| lexical-stress-classification | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| line-failure-annotation | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| lipsync-drift-correction | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| long-form-clip-miner | audio+video | clip_retrieval | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| mock-call-automation | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| multi-mic-bleed-attribution | audio+image | audio_visual_audit | resolution-drop / bitrate-crush | pending | pending |  |
| multi-utterance-pronunciation-errors | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| multicam-active-speaker-cut | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| musical-mood-shot-pick | audio+video | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| narration-drift-qc | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| narration-mars-rover | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| narration-music-ducking | audio | audio_production | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| narration-visual-align | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| near-duplicate-frame-dedup | image | clip_mining_retrieval | resolution-drop / bitrate-crush | pending | pending |  |
| ornament-classification-detection | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| page-photo-to-text | image+document | document_extraction | resolution-drop / bitrate-crush | pending | pending |  |
| partial-srt-resync | audio+video | captioning | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| phone-level-pronunciation-errors | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| phoneme-confusion-patterns | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| piano-practice-feedback | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| podcast-episode-assembly | audio | audio_production | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| polyphonic-piano-feedback | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| polyrhythm-accuracy-detection | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| pronunciation-error-flagging | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| proof-step-note | video+audio | lecture_understanding | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| prosody-multi-dim-selection | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| prosody-take-selection | audio+text | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| question-statement-intonation | audio | spoken_media_perception | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| quote-clip-retrieval | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| receipt-photo-to-json | image+document | document_extraction | resolution-drop / bitrate-crush | pending | pending |  |
| robotics-demo-command-audit | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| safe-single-cue-keep | video+audio | compliance | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| screenshare-deictic-grounding | video+audio | office_workflow | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| semantic-chaptering | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| semantic-image-retrieval | image | retrieval | resolution-drop / bitrate-crush | pending | pending |  |
| signal-based-qc-report | video+audio | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| slack-action-extraction | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| speaker-action-attribution | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| speaker-roster-identification | audio | spoken_media | faraway-speech / overlay-sample (cough/room/wind) | pending | pending |  |
| speedrun-input-tamper-detect | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| spoken-decision-cell-ref | video+audio | meeting_comprehension | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| spoken-vs-displayed-claim | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| sports-broadcast-events | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| stereo-channel-flip-repair | video+audio | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| stream-alert-ack-audit | video+audio | ui_event_audit | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| string-quartet-mistake-attribution | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| take-tone-reaction-pick | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| tempo-drift-detection | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| traffic-cam-incident-audit | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| travel-clip-retrieval | video | retrieval | resolution-drop / bitrate-crush | pending | pending |  |
| tutorial-edit-recreation | video+audio | media_production | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| vfr-drift-repair | audio+video | media_qa | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
| violin-intonation-detection | image+audio | media_production | resolution-drop / bitrate-crush | pending | pending |  |
| warehouse-sku-pack-audit | video+audio | dataset_annotation | resolution-drop / bitrate-crush (+ overlay-sample wind/babble) | pending | pending |  |
