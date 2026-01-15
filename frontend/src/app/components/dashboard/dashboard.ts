import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatSidenavModule } from '@angular/material/sidenav';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatMenuModule } from '@angular/material/menu';
import { MatTooltipModule } from '@angular/material/tooltip';
import { MatDividerModule } from '@angular/material/divider';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';

import { Api } from '../../services/api';
import { Requirement, Folder, RequirementCategory } from '../../models/requirement.interface';
import { RequirementList } from '../requirement-list/requirement-list';
import { FolderTree } from '../folder-tree/folder-tree';
import { RequirementForm } from '../requirement-form/requirement-form';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule,
    MatToolbarModule,
    MatSidenavModule,
    MatIconModule,
    MatButtonModule,
    MatFormFieldModule,
    MatInputModule,
    MatMenuModule,
    MatTooltipModule,
    MatDividerModule,
    MatDialogModule,
    RequirementList,
    FolderTree
  ],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.scss',
})
export class Dashboard implements OnInit {
  requirements: Requirement[] = [];
  filteredRequirements: Requirement[] = [];
  folders: Folder[] = [];
  selectedFolder: Folder | null = null;
  showSearch = false;
  searchQuery = '';

  constructor(
    private api: Api,
    private dialog: MatDialog
  ) {}

  ngOnInit(): void {
    this.loadRequirements();
    this.loadFolders();
  }

  loadRequirements(folderId?: number): void {
    this.api.getRequirements(folderId).subscribe(requirements => {
      this.requirements = requirements;
      this.filteredRequirements = requirements;
    });
  }

  loadFolders(): void {
    this.api.getFolders().subscribe(folders => {
      this.folders = folders;
    });
  }

  toggleSearch(): void {
    this.showSearch = !this.showSearch;
    if (!this.showSearch) {
      this.clearSearch();
    }
  }

  onSearch(): void {
    const query = this.searchQuery.toLowerCase();
    this.filteredRequirements = this.requirements.filter(req =>
      req.title.toLowerCase().includes(query) ||
      req.description.toLowerCase().includes(query) ||
      req.identifier.toLowerCase().includes(query)
    );
  }

  clearSearch(): void {
    this.searchQuery = '';
    this.filteredRequirements = this.requirements;
  }

  onFolderSelected(folder: Folder | null): void {
    this.selectedFolder = folder;
    this.loadRequirements(folder?.id);
  }

  createRequirement(): void {
    const dialogRef = this.dialog.open(RequirementForm, {
      width: '800px',
      data: { folderId: this.selectedFolder?.id }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadRequirements(this.selectedFolder?.id);
      }
    });
  }

  createFolder(): void {
    // TODO: Implement folder creation dialog
    console.log('Create folder');
  }

  onRequirementSelected(requirement: Requirement): void {
    const dialogRef = this.dialog.open(RequirementForm, {
      width: '800px',
      data: { requirement }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadRequirements(this.selectedFolder?.id);
      }
    });
  }

  onRequirementDeleted(requirement: Requirement): void {
    this.api.deleteRequirement(requirement.id).subscribe(() => {
      this.loadRequirements(this.selectedFolder?.id);
    });
  }

  filterByStatus(status: string): void {
    if (status === 'all') {
      this.filteredRequirements = this.requirements;
    } else {
      this.filteredRequirements = this.requirements.filter(req => req.status === status);
    }
  }

  filterByCategory(category: string): void {
    this.filteredRequirements = this.requirements.filter(req => req.category === category);
  }
}
