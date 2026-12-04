// Tracking attribution defaults.

import leadPolicy from '../spec/lead_policy.json'
import { toTrimmed } from './normalize.ts'

export interface TrackingFields {
  source: string
  campaign: string
  utmMedium: string
}

export function getTrackingFields(input: TrackingFields): TrackingFields {
  return {
    source: toTrimmed(input.source) || leadPolicy.defaultSource,
    campaign: toTrimmed(input.campaign) || leadPolicy.defaultCampaign,
    utmMedium: toTrimmed(input.utmMedium) || leadPolicy.defaultUtmMedium,
  }
}
