# Video Studio / UGC review

Social Sales Floor already describes [AI Video Studio](https://github.com/darrelldahlberg-aicode/social-sales-floor-/blob/main/docs/ai-video-studio.md). Keep one Video Studio entry in the existing Content Creation Engine. UGC supplies creator rules and shot requirements. General commercials, clips and explainers should reuse AI Video without requiring a creator campaign.

## Single preview runtime

Use [video_studio.py](https://github.com/darrelldahlberg-aicode/Content-Scaling/blob/main/video_studio.py) alone with Python 3.12, FFmpeg with drawtext and libx264, and ffprobe. Maintain the eight preview formats in this runtime. Previous separate Python helpers are historical references.

Slack request example: `video ugc Will this sectional fit?`

The host must verify Slack signatures, user access, client mapping and duplicate events before calling slack_preview. Adley supplies the subject and approved brief. Video Studio builds review cuts directly. Kimberly checks the revision and the authorized human decides on release. Keep the result in the original thread. Live Slack delivery requires host integration.

    python Content-Scaling/video_studio.py --test
    python Content-Scaling/video_studio.py "Will this sectional fit?"
    python Content-Scaling/video_studio.py "Will this sectional fit?" --pack /private/cleared --scope demo store run1 r1 --output /private/review

The second command lists missing shots. The third renders available formats. The prompt is a shared subject line. It does not generate footage or spoken dialogue. Each shot uses up to four seconds. Inspect captions, cropping and buyer audio before any final edit. Silent previews are for shot order only.

Use a trusted local operator pack outside Git. Store one real MP4 per shot key from the runtime FORMATS registry, such as feature.mp4. Use approved real product imagery. For a testimonial require genuine buyer footage plus release evidence. Example approved.json shape for a fictional demo:

```json
{
  "scope": {
    "client": "demo",
    "account": "store",
    "run": "run1",
    "revision": "r1"
  },
  "action": "preview",
  "assets": {
    "feature": {
      "approved": true,
      "evidence_ref": "fictional-feature",
      "expires": "2026-12-31"
    },
    "operation": {
      "approved": true,
      "evidence_ref": "fictional-operation",
      "expires": "2026-12-31"
    },
    "result": {
      "approved": true,
      "evidence_ref": "fictional-result",
      "expires": "2026-12-31"
    }
  }
}
```

This file records operator decisions. It does not authenticate them. Never accept an uploaded pack from an untrusted user. Keep one scope per folder. Use a fresh revision for a new cut. No posting, paid use or provider calls. Live integration still requires authenticated account resolution, durable job tracking, private asset storage, review callbacks to the original Adley command and Kimberly review. The existing synthetic v2 receiver stays isolated.
