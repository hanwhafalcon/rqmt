import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  Requirement,
  RequirementCreate,
  RequirementUpdate,
  Folder,
  FolderCreate,
  RequirementLink,
  RequirementLinkCreate,
  RequirementAnalysis
} from '../models/requirement.interface';

@Injectable({
  providedIn: 'root',
})
export class Api {
  private baseUrl = 'http://localhost:8000/api/v1';

  constructor(private http: HttpClient) {}

  // Requirements
  getRequirements(folderId?: number): Observable<Requirement[]> {
    const params = folderId ? { folder_id: folderId.toString() } : {};
    return this.http.get<Requirement[]>(`${this.baseUrl}/requirements`, { params });
  }

  getRequirement(id: number): Observable<Requirement> {
    return this.http.get<Requirement>(`${this.baseUrl}/requirements/${id}`);
  }

  createRequirement(requirement: RequirementCreate): Observable<Requirement> {
    return this.http.post<Requirement>(`${this.baseUrl}/requirements`, requirement);
  }

  updateRequirement(id: number, requirement: RequirementUpdate): Observable<Requirement> {
    return this.http.put<Requirement>(`${this.baseUrl}/requirements/${id}`, requirement);
  }

  deleteRequirement(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/requirements/${id}`);
  }

  analyzeRequirement(text: string): Observable<RequirementAnalysis> {
    return this.http.post<RequirementAnalysis>(`${this.baseUrl}/requirements/analyze`, null, {
      params: { text }
    });
  }

  // Folders
  getFolders(parentId?: number): Observable<Folder[]> {
    const params = parentId ? { parent_id: parentId.toString() } : {};
    return this.http.get<Folder[]>(`${this.baseUrl}/folders`, { params });
  }

  getFolder(id: number): Observable<Folder> {
    return this.http.get<Folder>(`${this.baseUrl}/folders/${id}`);
  }

  createFolder(folder: FolderCreate): Observable<Folder> {
    return this.http.post<Folder>(`${this.baseUrl}/folders`, folder);
  }

  updateFolder(id: number, folder: Partial<FolderCreate>): Observable<Folder> {
    return this.http.put<Folder>(`${this.baseUrl}/folders/${id}`, folder);
  }

  deleteFolder(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/folders/${id}`);
  }

  // Links
  getLinks(requirementId?: number): Observable<RequirementLink[]> {
    const params = requirementId ? { requirement_id: requirementId.toString() } : {};
    return this.http.get<RequirementLink[]>(`${this.baseUrl}/links`, { params });
  }

  createLink(link: RequirementLinkCreate): Observable<RequirementLink> {
    return this.http.post<RequirementLink>(`${this.baseUrl}/links`, link);
  }

  deleteLink(id: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/links/${id}`);
  }
}
