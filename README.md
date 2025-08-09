# Update Homebrew Formula Action

A GitHub Action to automatically update Homebrew formulae with new versions and commit revisions. This action is designed to work with Git-based Homebrew formulae that use `tag` and `revision` fields.

## Features

- ✅ Updates Homebrew formulae automatically on tag pushes
- ✅ Works with any Homebrew tap repository
- ✅ Handles Git tag and revision updates
- ✅ Includes error handling and validation
- ✅ Provides outputs for downstream actions
- ✅ Cleans up temporary files automatically
- ✅ Supports custom commit author configuration

## Usage

### Basic Usage

```yaml
- name: Update Homebrew formula
  uses: wyattjoh/homebrew-bump-revision@v1
  with:
    tap: username/homebrew-tap
    formula: my-formula
    github-token: ${{ secrets.GITHUB_TOKEN }}
```

### Advanced Usage

```yaml
- name: Update Homebrew formula
  uses: wyattjoh/homebrew-bump-revision@v1
  with:
    tap: username/homebrew-tap
    formula: my-formula
    source-repository: username/my-project  # Optional, defaults to current repo
    github-token: ${{ secrets.GITHUB_TOKEN }}
    git-user-name: "Release Bot"
    git-user-email: "releases@example.com"
```

### Complete Workflow Example

```yaml
name: Release and Update Homebrew

on:
  push:
    tags:
      - "v*"

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Build and release
        # Your build steps here
        run: echo "Building release..."

      - name: Update Homebrew formula
        uses: wyattjoh/homebrew-bump-revision@v1
        with:
          tap: username/homebrew-tap
          formula: my-app
          github-token: ${{ secrets.GITHUB_TOKEN }}
```

## Inputs

| Input | Description | Required | Default |
|-------|-------------|----------|---------|
| `tap` | The Homebrew tap repository (e.g., `user/homebrew-tap`) | Yes | - |
| `formula` | The name of the formula to update | Yes | - |
| `source-repository` | The source repository to get the revision from | No | `${{ github.repository }}` |
| `github-token` | GitHub token with access to the tap repository | Yes | - |
| `git-user-name` | Git user name for commits | No | `github-actions[bot]` |
| `git-user-email` | Git user email for commits | No | `41898282+github-actions[bot]@users.noreply.github.com` |

## Outputs

| Output | Description |
|--------|-------------|
| `tag` | The tag that was used for the update |
| `revision` | The revision SHA that was used for the update |

### Using Outputs

```yaml
- name: Update Homebrew formula
  id: homebrew-update
  uses: wyattjoh/homebrew-bump-revision@v1
  with:
    tap: username/homebrew-tap
    formula: my-formula
    github-token: ${{ secrets.GITHUB_TOKEN }}

- name: Print update info
  run: |
    echo "Updated to tag: ${{ steps.homebrew-update.outputs.tag }}"
    echo "Using revision: ${{ steps.homebrew-update.outputs.revision }}"
```

## Supported Formula Format

This action works with Homebrew formulae that use the Git `tag` and `revision` format:

```ruby
class MyFormula < Formula
  desc "My awesome application"
  homepage "https://github.com/username/my-app"
  url "https://github.com/username/my-app.git",
      tag:      "v1.0.0",
      revision: "abc123def456..."
  license "MIT"

  def install
    # Installation steps
  end
end
```

The action will update the `tag` and `revision` fields with the new values from your release.

## How It Works

1. **Triggered by tag push**: The action is designed to run when you push a new tag
2. **Checkout tap repository**: Downloads your Homebrew tap repository
3. **Extract version info**: Gets the tag name and commit SHA from the GitHub context
4. **Update formula**: Modifies the `tag` and `revision` fields in your formula file
5. **Commit and push**: Creates a commit with the updated formula and pushes to the tap
6. **Cleanup**: Removes temporary files and directories

## Requirements

- The action must run after a Git tag is pushed (triggered by `on.push.tags`)
- Your GitHub token must have write access to the tap repository
- The formula file must exist at `Formula/{formula-name}.rb` in the tap repository
- The formula must use the `tag` and `revision` format (not `url` and `sha256`)

## Error Handling

The action includes several safety checks:

- ✅ Validates that the formula file exists
- ✅ Creates backups before making changes
- ✅ Checks if changes are actually needed
- ✅ Verifies staged changes before committing
- ✅ Provides clear error messages

## Troubleshooting

### Formula file not found
```
Error: Formula file Formula/my-formula.rb not found
```
**Solution**: Ensure the formula name matches the actual file name in your tap repository.

### No changes needed
```
No changes needed - formula already up to date
```
**Solution**: This is normal if the formula is already at the latest version.

### Permission denied
```
Permission denied (publickey)
```
**Solution**: Ensure your GitHub token has write access to the tap repository.

## Security Considerations

- Use the minimum required permissions for your GitHub token
- Consider using a dedicated service account or bot token
- The action automatically cleans up temporary files to avoid leaking sensitive data

## License

MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Changelog

### v1.0.0
- Initial release
- Support for Git-based Homebrew formulae
- Automatic cleanup and error handling
- Configurable commit author