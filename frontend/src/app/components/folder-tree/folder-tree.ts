import { Component, Input, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatTreeModule } from '@angular/material/tree';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { Folder } from '../../models/requirement.interface';

@Component({
  selector: 'app-folder-tree',
  standalone: true,
  imports: [CommonModule, MatTreeModule, MatIconModule, MatButtonModule],
  templateUrl: './folder-tree.html',
  styleUrl: './folder-tree.scss',
})
export class FolderTree {
  @Input() folders: Folder[] = [];
  @Input() selectedFolder: Folder | null = null;
  @Output() folderSelected = new EventEmitter<Folder | null>();

  onSelectFolder(folder: Folder | null): void {
    this.folderSelected.emit(folder);
  }

  isSelected(folder: Folder | null): boolean {
    return this.selectedFolder?.id === folder?.id;
  }
}
