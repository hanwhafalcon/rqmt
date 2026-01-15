import { Component, Input, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MatChipsModule } from '@angular/material/chips';
import { MatTooltipModule } from '@angular/material/tooltip';
import { Requirement, RequirementCategory } from '../../models/requirement.interface';

@Component({
  selector: 'app-requirement-list',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatIconModule,
    MatButtonModule,
    MatChipsModule,
    MatTooltipModule
  ],
  templateUrl: './requirement-list.html',
  styleUrl: './requirement-list.scss',
})
export class RequirementList {
  @Input() requirements: Requirement[] = [];
  @Output() requirementSelected = new EventEmitter<Requirement>();
  @Output() requirementDeleted = new EventEmitter<Requirement>();

  getCategoryColor(category: RequirementCategory): string {
    switch (category) {
      case RequirementCategory.MANDATORY:
        return 'accent';
      case RequirementCategory.OPTIONAL:
        return 'primary';
      default:
        return '';
    }
  }

  getStatusColor(status: string): string {
    switch (status) {
      case 'approved':
        return 'green';
      case 'rejected':
        return 'red';
      default:
        return 'gray';
    }
  }

  onSelect(requirement: Requirement): void {
    this.requirementSelected.emit(requirement);
  }

  onDelete(event: Event, requirement: Requirement): void {
    event.stopPropagation();
    if (confirm(`Delete requirement ${requirement.identifier}?`)) {
      this.requirementDeleted.emit(requirement);
    }
  }
}
