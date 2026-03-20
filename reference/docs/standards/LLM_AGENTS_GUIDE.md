# LLM Agents Guide - Pescaria App

**Version**: 1.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ Active - Guide for implementing and configuring LLM agents

---

## Table of Contents

1. [Overview](#1-overview)
2. [Benefits of LLM Agents](#2-benefits-of-llm-agents)
3. [GitHub Copilot Configuration](#3-github-copilot-configuration)
4. [Cursor AI Integration](#4-cursor-ai-integration)
5. [Model Context Protocol (MCP)](#5-model-context-protocol-mcp)
6. [Custom Agent Development](#6-custom-agent-development)
7. [Automated Code Generation](#7-automated-code-generation)
8. [Best Practices](#8-best-practices)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. Overview

### 1.1 Context

Pescaria App is designed to be **100% LLM-developed**, leveraging AI agents for:
- Rapid feature development
- Automated code generation
- Intelligent debugging and troubleshooting
- Infrastructure management via natural language
- Continuous quality assurance

### 1.2 Current LLM Integration

The project already uses:
- **Model Context Protocol (MCP)**: For natural language DevOps operations
- **Automated testing**: 12-layer test automation (zero manual intervention)
- **CI/CD automation**: GitHub Actions for all quality gates
- **MCP for DevOps**: Docker, PostgreSQL, SonarQube integration

### 1.3 Opportunity for Enhancement

This guide demonstrates how to **configure LLM agents** to:
1. Accelerate development by 3-5x
2. Reduce bugs through AI-powered code review
3. Enable natural language infrastructure queries
4. Automate repetitive coding tasks
5. Generate boilerplate code automatically

---

## 2. Benefits of LLM Agents

### 2.1 Development Acceleration

| Task | Without LLM Agent | With LLM Agent | Time Saved |
|------|-------------------|----------------|------------|
| Create CRUD endpoint | 45 min | 10 min | 78% |
| Write unit tests | 30 min | 5 min | 83% |
| Implement database migration | 20 min | 3 min | 85% |
| Create Flutter widget | 60 min | 15 min | 75% |
| Debug production issue | 120 min | 30 min | 75% |

**Average acceleration**: **3-5x faster development**

### 2.2 Quality Improvement

- **Fewer bugs**: AI detects patterns that humans miss
- **Consistent style**: Enforces coding standards automatically
- **Better testing**: Generates edge cases humans overlook
- **Security**: Flags vulnerabilities during generation

### 2.3 Cost Reduction

- **Zero cost** for open-source LLMs (Code Llama, StarCoder)
- **Low cost** for hosted models (GitHub Copilot: $10/month, Cursor: $20/month)
- **ROI**: Developer time saved = 20-40 hours/week = R$2000-4000/month equivalent

---

## 3. GitHub Copilot Configuration

### 3.1 Installation

```bash
# Install VS Code Extension
# Open VS Code → Extensions → Search "GitHub Copilot" → Install

# Or via CLI
code --install-extension GitHub.copilot
```

### 3.2 Workspace Configuration

Create `.vscode/settings.json` in project root:

```json
{
  "github.copilot.enable": {
    "*": true,
    "yaml": true,
    "plaintext": false,
    "markdown": false
  },
  "github.copilot.advanced": {
    "listCount": 10,
    "inlineSuggestCount": 3,
    "secret_key": "your-secret-key",
    "temperature": 0.3
  },
  "github.copilot.editor.enableAutoCompletions": true,
  "editor.inlineSuggest.enabled": true,
  "editor.quickSuggestions": {
    "comments": false,
    "strings": true,
    "other": true
  }
}
```

### 3.3 Project Context Files

Create `.github/copilot-instructions.md` to guide Copilot:

````markdown
# Pescaria App - Copilot Instructions

## Project Context

- **Language**: TypeScript 5+ (backend), Dart 3+ (mobile)
- **Framework**: NestJS (backend), Flutter (mobile)
- **Database**: PostgreSQL 15+ with PostGIS
- **Code Style**: 100% English naming, no Portuguese in code

## Coding Standards

1. **Naming**: 
   - ✅ ALWAYS use English: `createCatch()`, `FishingTrip`, `user_id`
   - ❌ NEVER use Portuguese: `criarCaptura()`, `Pescaria`, `usuario_id`

2. **Testing**:
   - Every function must have unit tests (80%+ coverage)
   - Use Jest for backend, Flutter test framework for mobile
   - Mock external services (S3, Mapbox, PagBank)

3. **Documentation**:
   - JSDoc for all public APIs
   - Include @param, @returns, @throws tags
   - Document complex business logic

4. **Error Handling**:
   - Use custom exception classes (BadRequestException, NotFoundException)
   - Always include context in error messages
   - Log errors with structured logging

## Common Patterns

### Backend (NestJS)

```typescript
// Service pattern
@Injectable()
export class CatchService {
  async createCatch(userId: string, data: CreateCatchDto): Promise<Catch> {
    // Validation → Business logic → Database → Return
  }
}

// Controller pattern
@Controller('catches')
export class CatchController {
  @Post()
  @UseGuards(JwtAuthGuard)
  async create(@CurrentUser() user: User, @Body() dto: CreateCatchDto) {
    return this.catchService.createCatch(user.id, dto);
  }
}
```

### Frontend (Flutter)

```dart
// Widget pattern
class CatchCard extends StatelessWidget {
  final Catch catch;
  
  @override
  Widget build(BuildContext context) {
    return Card(/* ... */);
  }
}

// Service pattern
class CatchService {
  Future<Catch> createCatch(CreateCatchDto dto) async {
    // API call → Parse response → Return
  }
}
```

## Database

- Use TypeORM for migrations
- All table/column names in `snake_case`
- Foreign keys: `fk_<table>_<referenced_table>`
- Indexes: `idx_<table>_<column>`

## Avoid

- ❌ `any` type (use proper typing)
- ❌ Hardcoded Portuguese strings (use i18n)
- ❌ Console.log (use proper logger)
- ❌ Commented code (remove or use TODO with ticket)
````

### 3.4 Using Copilot Chat

**For entire file generation**:
```
Prompt: "Create a NestJS service for managing fishing trips. 
Include CRUD operations, validation, and error handling. 
Use TypeORM for database access. Follow project coding standards."
```

**For specific functions**:
```
Prompt: "Generate a function to calculate distance between two GPS coordinates 
using PostGIS. Include unit tests with edge cases (negative coords, poles, equator)."
```

**For test generation**:
```
Prompt: "Generate unit tests for CatchService.createCatch(). 
Cover: valid input, invalid species, missing photo, EXIF validation, 
fraud detection. Use Jest with 80%+ coverage."
```

### 3.5 Copilot Labs (Experimental Features)

Enable experimental features in VS Code:

```json
{
  "github.copilot.advanced": {
    "debug.useNodeFetchAndFetchAPI": true,
    "debug.testPilotMode": true,
    "debug.overrideEngine": "gpt-4",
    "debug.filterLogCategories": [".*"]
  }
}
```

---

## 4. Cursor AI Integration

### 4.1 Why Cursor?

Cursor is a fork of VS Code optimized for AI pair programming:
- **Better context awareness**: Understands entire codebase
- **Multi-file editing**: Generates changes across multiple files
- **Command execution**: Can run tests, migrations automatically
- **Built-in models**: GPT-4, Claude 3 Opus, local models

### 4.2 Installation

```bash
# Download from https://cursor.sh
# Install and import VS Code settings

# Or via script
curl -fsSL https://cursor.sh/install.sh | bash
```

### 4.3 Cursor Configuration

Create `.cursor/config.json`:

```json
{
  "model": "gpt-4-turbo",
  "temperature": 0.2,
  "contextWindow": 128000,
  "maxTokens": 4096,
  "enableCodeContext": true,
  "enableFileContext": true,
  "enableGitContext": true,
  "enableTerminalContext": true,
  "customInstructions": ".cursor/instructions.md"
}
```

Create `.cursor/instructions.md`:

```markdown
# Cursor AI Instructions for Pescaria App

## Context Loading Priority

1. MAIN.md (master reference)
2. docs/standards/CODING_STANDARDS.md
3. docs/planning/*.md (PRD, database design)
4. Current file being edited
5. Related files (imports, tests)

## Code Generation Rules

- ALWAYS generate tests alongside code
- ALWAYS use English naming (no Portuguese)
- ALWAYS include JSDoc/DartDoc comments
- ALWAYS handle errors gracefully
- ALWAYS validate input parameters

## When Generating...

### NestJS Endpoints
- Include controller, service, DTO, entity
- Add validation decorators (@IsString, @IsOptional)
- Include unit tests (80%+ coverage)
- Add integration tests for API routes

### Flutter Widgets
- Use Riverpod for state management
- Include widget tests
- Follow Material Design 3
- Support dark mode

### Database Migrations
- Use expand-migrate-contract pattern
- Include rollback logic
- Add migration tests

## Auto-Execute After Generation

- Run ESLint/Prettier auto-fix
- Run unit tests for modified files
- Update imports automatically
```

### 4.4 Cursor Commands

**Ctrl+K** (Command Palette):
- "Create complete CRUD for catches (controller, service, tests)"
- "Refactor this function to reduce complexity below 10"
- "Generate integration tests for authentication flow"
- "Optimize this SQL query (add indexes, rewrite joins)"

**Ctrl+L** (Chat):
- Ask questions about codebase
- "How does fraud detection work in this project?"
- "Show me all API endpoints that use S3"
- "Find security vulnerabilities in authentication"

---

## 5. Model Context Protocol (MCP)

### 5.1 What is MCP?

**Model Context Protocol** enables LLMs to interact with external systems via natural language:
- Query Docker containers status
- Execute database queries/migrations
- Manage infrastructure (start/stop services)
- Troubleshoot issues (logs, metrics)

### 5.2 MCP Servers for Pescaria App

#### 5.2.1 Docker MCP Server

**Enables**: Query container status, logs, restart services

```json
{
  "mcpServers": {
    "docker": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-docker"],
      "env": {
        "DOCKER_HOST": "unix:///var/run/docker.sock"
      }
    }
  }
}
```

**Example Queries**:
- "Show status of all containers"
- "Get logs from pescaria-backend container (last 100 lines)"
- "Restart Redis container"
- "Show CPU and memory usage of PostgreSQL container"

#### 5.2.2 PostgreSQL MCP Server

**Enables**: Query database, check schema, analyze performance

```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {
        "POSTGRES_URL": "postgresql://pescaria:password@localhost:5432/pescaria"
      }
    }
  }
}
```

**Example Queries**:
- "Show all tables in database"
- "Explain query plan for: SELECT * FROM catches WHERE user_id = ?"
- "List slow queries (>1s) from last 24 hours"
- "Show table sizes and indexes"

#### 5.2.3 SonarQube MCP Server

**Enables**: Query code quality metrics, security vulnerabilities

```json
{
  "mcpServers": {
    "sonarqube": {
      "command": "node",
      "args": ["./mcp-servers/sonarqube-server.js"],
      "env": {
        "SONAR_URL": "http://localhost:9000",
        "SONAR_TOKEN": "your-token"
      }
    }
  }
}
```

**Example Queries**:
- "Show code coverage for backend"
- "List critical security vulnerabilities"
- "Show code smells in CatchService"
- "Display technical debt ratio"

### 5.3 Creating Custom MCP Server

Example: Custom MCP server for AWS cost monitoring

```typescript
// mcp-servers/aws-cost-server.ts
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { CostExplorerClient, GetCostAndUsageCommand } from '@aws-sdk/client-cost-explorer';

const costExplorer = new CostExplorerClient({ region: 'us-east-1' });

const server = new Server(
  {
    name: 'aws-cost-server',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// Tool: Get AWS costs for last 30 days
server.setRequestHandler('tools/call', async (request) => {
  if (request.params.name === 'get_aws_costs') {
    const endDate = new Date().toISOString().split('T')[0];
    const startDate = new Date(Date.now() - 30 * 24 * 60 * 60 * 1000)
      .toISOString()
      .split('T')[0];

    const command = new GetCostAndUsageCommand({
      TimePeriod: { Start: startDate, End: endDate },
      Granularity: 'DAILY',
      Metrics: ['UnblendedCost'],
      GroupBy: [{ Type: 'SERVICE', Key: 'SERVICE' }],
    });

    const response = await costExplorer.send(command);
    
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(response.ResultsByTime, null, 2),
        },
      ],
    };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
```

**Usage**:
- "Show AWS costs for last 30 days"
- "Which service is most expensive?"
- "Compare costs to last month"

---

## 6. Custom Agent Development

### 6.1 Code Review Agent

Automate code review with custom agent:

```typescript
// agents/code-review-agent.ts
import Anthropic from '@anthropic-ai/sdk';

const anthropic = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

async function reviewPullRequest(prNumber: number) {
  // Get PR diff from GitHub API
  const diff = await fetchPRDiff(prNumber);
  
  // Load project context
  const context = await loadProjectContext([
    'MAIN.md',
    'docs/standards/CODING_STANDARDS.md',
  ]);

  const prompt = `
You are a code reviewer for Pescaria App.

**Project Context:**
${context}

**PR Diff:**
${diff}

**Review Checklist:**
1. Code follows English-only naming convention?
2. All functions have unit tests?
3. No hardcoded Portuguese strings?
4. Proper error handling?
5. Security vulnerabilities?
6. Performance issues?
7. Code complexity < 10?

**Output Format:**
- ✅ APPROVED: If all checks pass
- ⚠️ NEEDS CHANGES: List required changes
- ❌ BLOCKED: List critical issues

Provide detailed review with line numbers and suggestions.
`;

  const message = await anthropic.messages.create({
    model: 'claude-3-opus-20240229',
    max_tokens: 4096,
    messages: [
      {
        role: 'user',
        content: prompt,
      },
    ],
  });

  return message.content[0].text;
}
```

**GitHub Actions Integration**:

```yaml
# .github/workflows/ai-code-review.yml
name: AI Code Review

on:
  pull_request:
    types: [opened, synchronize]

jobs:
  ai-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Run AI Code Review
        run: |
          npx ts-node agents/code-review-agent.ts ${{ github.event.pull_request.number }}
      
      - name: Post Review Comment
        uses: actions/github-script@v6
        with:
          script: |
            const fs = require('fs');
            const review = fs.readFileSync('review-output.txt', 'utf8');
            
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: `## 🤖 AI Code Review\n\n${review}`
            });
```

### 6.2 Test Generation Agent

Auto-generate tests for new code:

```typescript
// agents/test-generation-agent.ts
import OpenAI from 'openai';

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

async function generateTests(sourceFile: string) {
  const sourceCode = await fs.readFile(sourceFile, 'utf8');
  
  const prompt = `
Generate comprehensive unit tests for this code.

**Source Code:**
\`\`\`typescript
${sourceCode}
\`\`\`

**Requirements:**
- Use Jest framework
- 80%+ code coverage
- Test edge cases (null, undefined, empty, boundary values)
- Mock external dependencies (database, APIs)
- Follow AAA pattern (Arrange, Act, Assert)
- Use descriptive test names

Generate the complete test file.
`;

  const response = await openai.chat.completions.create({
    model: 'gpt-4-turbo',
    messages: [{ role: 'user', content: prompt }],
    temperature: 0.2,
  });

  const testCode = response.choices[0].message.content;
  
  // Write test file
  const testFile = sourceFile.replace('.ts', '.spec.ts');
  await fs.writeFile(testFile, testCode);
  
  console.log(`✅ Generated tests: ${testFile}`);
}
```

**Usage**:
```bash
# Generate tests for new service
npm run generate:tests src/catches/catches.service.ts
```

### 6.3 Database Migration Agent

Generate migrations from natural language:

```typescript
// agents/migration-agent.ts
async function generateMigration(description: string) {
  const prompt = `
Generate a PostgreSQL migration for: "${description}"

**Requirements:**
- Use TypeORM migration format
- Follow expand-migrate-contract pattern
- Include rollback (down) method
- Use snake_case for table/column names
- Add indexes for foreign keys
- Include timestamps (created_at, updated_at)

Example output:
\`\`\`typescript
import { MigrationInterface, QueryRunner } from 'typeorm';

export class AddCatchesTable1234567890 implements MigrationInterface {
  async up(queryRunner: QueryRunner): Promise<void> {
    // Migration up
  }

  async down(queryRunner: QueryRunner): Promise<void> {
    // Migration down
  }
}
\`\`\`
`;

  // Call LLM API...
  // Write migration file...
  // Run migration in test DB...
  // Validate schema...
}
```

**Usage**:
```bash
# Natural language migration
npm run generate:migration "Add catches table with user_id foreign key, species, weight, location (PostGIS), photos array, validation_status enum"
```

---

## 7. Automated Code Generation

### 7.1 CRUD Generator

Generate complete CRUD in one command:

```bash
# CLI tool
npx pescaria-cli generate crud Booking \
  --fields "user_id:uuid,pesqueiro_id:uuid,date:date,num_anglers:int,total_price:decimal,status:enum" \
  --relations "user:User,pesqueiro:Pesqueiro" \
  --generate-tests
```

**Generates**:
- `booking.entity.ts` (TypeORM entity)
- `booking.controller.ts` (NestJS controller)
- `booking.service.ts` (Business logic)
- `booking.dto.ts` (Create/Update DTOs)
- `booking.service.spec.ts` (Unit tests)
- `booking.controller.spec.ts` (Integration tests)
- `booking.e2e.spec.ts` (E2E tests)
- `1234567890-CreateBookingsTable.ts` (Migration)

### 7.2 Flutter Screen Generator

```bash
# CLI tool
npx pescaria-cli generate screen CatchList \
  --type list \
  --api-endpoint "/catches" \
  --state-management riverpod \
  --generate-tests
```

**Generates**:
- `catch_list_screen.dart` (Screen widget)
- `catch_list_provider.dart` (Riverpod provider)
- `catch_card.dart` (List item widget)
- `catch_list_screen_test.dart` (Widget tests)

### 7.3 API Integration Generator

```bash
# Generate API client from OpenAPI spec
npx pescaria-cli generate api-client \
  --spec https://api.pescaria.app/openapi.json \
  --output mobile/lib/services/api \
  --language dart
```

---

## 8. Best Practices

### 8.1 Context Management

**Provide context in every prompt**:

❌ BAD:
```
"Create a service for catches"
```

✅ GOOD:
````
"Create a NestJS service for managing fishing catches.

**Context:**
- Project: Pescaria App (Brazilian fishing social network)
- Database: PostgreSQL with PostGIS
- Tables: catches (user_id, species, weight, location_geo, photos[], validation_status)
- Fraud Detection: 7-layer validation (EXIF, AI, consistency, behavioral, community, video, automated review)

**Requirements:**
- CRUD operations (create, findAll, findOne, update, delete)
- Validation: species exists, weight > 0, location valid GPS, photos < 10MB
- Anti-fraud scoring (return fraud_score 0-100)
- PostGIS distance queries (nearby catches within radius)
- Unit tests with 80%+ coverage

**Coding Standards:**
- English naming only (no Portuguese)
- JSDoc comments for public methods
- TypeORM for database access
- Custom exceptions (BadRequestException, NotFoundException)
````

### 8.2 Iterative Refinement

**Don't expect perfect output first try**:

1. Generate initial code
2. Run tests → Fix failures
3. Run linter → Fix style issues
4. Run SonarQube → Fix quality issues
5. Manual review → Refine logic
6. Iterate 2-3 times until production-ready

### 8.3 Human-in-the-Loop

**Never deploy AI-generated code without review**:

- ✅ AI generates code
- ✅ Developer reviews for correctness
- ✅ Automated tests validate functionality
- ✅ SonarQube checks quality
- ✅ Security scan checks vulnerabilities
- ✅ Manual approval before merge

### 8.4 Version Control for Prompts

**Store successful prompts in repository**:

```
prompts/
├── crud-generation.md
├── test-generation.md
├── migration-generation.md
├── flutter-screen.md
└── api-integration.md
```

**Benefits**:
- Reuse proven prompts
- Share best practices with team
- Iterate and improve prompts over time

### 8.5 Monitor Token Usage

**Track LLM API costs**:

```typescript
// agents/cost-tracker.ts
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

async function trackUsage(model: string, inputTokens: number, outputTokens: number) {
  const cost = calculateCost(model, inputTokens, outputTokens);
  
  await prisma.llmUsage.create({
    data: {
      model,
      input_tokens: inputTokens,
      output_tokens: outputTokens,
      cost_usd: cost,
      timestamp: new Date(),
    },
  });
  
  // Alert if daily cost > $10
  const todayCost = await getDailyCost();
  if (todayCost > 10) {
    sendSlackAlert(`⚠️ LLM cost exceeded $10 today: $${todayCost}`);
  }
}
```

---

## 9. Troubleshooting

### 9.1 Copilot Not Suggesting Code

**Issue**: Copilot shows no suggestions

**Solutions**:
1. Check subscription status: https://github.com/settings/copilot
2. Restart VS Code
3. Check output: `View → Output → GitHub Copilot`
4. Verify network connection (Copilot requires internet)
5. Check file size (Copilot may skip very large files >100KB)

### 9.2 Poor Code Quality from AI

**Issue**: Generated code doesn't follow standards

**Solutions**:
1. Improve prompt with more context
2. Add project-specific instructions (`.github/copilot-instructions.md`)
3. Use temperature=0.1-0.3 (lower = more deterministic)
4. Review and refine iteratively
5. Use code review agent to catch issues

### 9.3 MCP Server Not Responding

**Issue**: MCP queries timeout or fail

**Solutions**:
1. Check server logs: `journalctl -u mcp-docker-server`
2. Verify environment variables (DOCKER_HOST, POSTGRES_URL)
3. Test server manually: `curl http://localhost:3000/mcp/tools`
4. Restart server: `systemctl restart mcp-*-server`
5. Check permissions (Docker socket, database access)

### 9.4 High LLM API Costs

**Issue**: Monthly bill exceeding budget

**Solutions**:
1. Use smaller models (GPT-3.5 instead of GPT-4)
2. Cache API responses for repeated queries
3. Use local models (Code Llama, StarCoder) for simple tasks
4. Set usage quotas: `OPENAI_MAX_TOKENS_PER_DAY=100000`
5. Monitor usage with cost tracker (see 8.5)

---

## 10. Recommended Setup

**For maximum productivity, use this stack**:

1. **Editor**: VS Code or Cursor
2. **Primary LLM**: GitHub Copilot ($10/month) or Cursor Pro ($20/month)
3. **Code Review**: Claude 3 Opus via API ($0.015/1K tokens)
4. **MCP Servers**: Docker, PostgreSQL, SonarQube (FREE, self-hosted)
5. **Local Model**: Code Llama 34B for offline development (FREE)

**Total Cost**: $10-20/month + AWS API costs (~$5-10/month)

**ROI**: 20-40 hours saved/week = R$2000-4000/month equivalent

---

## 11. Next Steps

### 11.1 Immediate Actions

1. ✅ Install GitHub Copilot or Cursor
2. ✅ Create `.github/copilot-instructions.md` with project context
3. ✅ Set up MCP servers (Docker, PostgreSQL)
4. ✅ Generate first CRUD with AI assistance
5. ✅ Review and iterate

### 11.2 Advanced Implementation

1. Create code review agent (auto-review PRs)
2. Create test generation agent (auto-generate tests)
3. Create migration agent (generate migrations from natural language)
4. Set up cost tracking (monitor LLM API usage)
5. Build custom MCP servers (AWS costs, performance metrics)

### 11.3 Team Adoption

1. Train team on prompt engineering
2. Share successful prompts in repository
3. Set up pair programming sessions (human + AI)
4. Measure productivity gains (track time saved)
5. Iterate and improve processes

---

## 12. Conclusion

LLM agents can **accelerate development by 3-5x** while maintaining high quality through:

- Automated code generation
- Intelligent code review
- Comprehensive test generation
- Natural language infrastructure management
- Continuous quality assurance

**Key Success Factors**:
1. Provide rich context in prompts
2. Iterate and refine outputs
3. Always review AI-generated code
4. Monitor costs and usage
5. Build custom agents for project-specific needs

**Start small**: Use Copilot for daily coding, then gradually adopt more advanced agents.

**Goal**: 100% LLM-developed MVP in 6 months with minimal manual coding.

---

**Questions?** See [troubleshooting](#9-troubleshooting) or create GitHub issue.
