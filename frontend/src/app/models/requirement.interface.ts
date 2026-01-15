export enum RequirementCategory {
  MANDATORY = 'mandatory',
  OPTIONAL = 'optional',
  UNKNOWN = 'unknown'
}

export enum LinkType {
  DERIVES_FROM = 'derives_from',
  SATISFIES = 'satisfies',
  VERIFIES = 'verifies',
  CONFLICTS_WITH = 'conflicts_with',
  DEPENDS_ON = 'depends_on',
  RELATED_TO = 'related_to'
}

export interface Requirement {
  id: number;
  identifier: string;
  title: string;
  description: string;
  category: RequirementCategory;
  actor?: string;
  verb?: string;
  entity?: string;
  priority: string;
  status: string;
  folder_id?: number;
  created_at: string;
  updated_at: string;
}

export interface RequirementCreate {
  title: string;
  description: string;
  folder_id?: number;
  priority?: string;
  status?: string;
}

export interface RequirementUpdate {
  identifier?: string;
  title?: string;
  description?: string;
  category?: RequirementCategory;
  priority?: string;
  status?: string;
  folder_id?: number;
}

export interface Folder {
  id: number;
  name: string;
  description?: string;
  parent_id?: number;
  created_at: string;
  updated_at: string;
}

export interface FolderCreate {
  name: string;
  description?: string;
  parent_id?: number;
}

export interface RequirementLink {
  id: number;
  source_id: number;
  target_id: number;
  link_type: LinkType;
  description?: string;
  created_at: string;
}

export interface RequirementLinkCreate {
  source_id: number;
  target_id: number;
  link_type: LinkType;
  description?: string;
}

export interface RequirementAnalysis {
  category: RequirementCategory;
  actor?: string;
  verb?: string;
  entity?: string;
}
