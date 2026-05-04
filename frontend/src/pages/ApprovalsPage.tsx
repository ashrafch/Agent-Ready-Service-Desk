import { Button, Group, Paper, Table, Text, Title } from '@mantine/core';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function ApprovalsPage() {
  const queryClient = useQueryClient();
  const approvals = useQuery({ queryKey: ['approvals'], queryFn: api.approvals });
  const approve = useMutation({
    mutationFn: api.approve,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['approvals'] }),
  });
  const reject = useMutation({
    mutationFn: api.reject,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['approvals'] }),
  });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Approvals</Title>
          <Text c="dimmed">Human review for sensitive agent and workflow actions.</Text>
        </div>
      </div>
      <StateView isLoading={approvals.isLoading} error={approvals.error}>
        <Paper withBorder radius="sm">
          <div className="tableWrap">
            <Table striped highlightOnHover verticalSpacing="sm">
              <Table.Thead>
                <Table.Tr>
                  <Table.Th>Action</Table.Th>
                  <Table.Th>Risk</Table.Th>
                  <Table.Th>Status</Table.Th>
                  <Table.Th>Summary</Table.Th>
                  <Table.Th />
                </Table.Tr>
              </Table.Thead>
              <Table.Tbody>
                {approvals.data?.map((approval) => (
                  <Table.Tr key={approval.id}>
                    <Table.Td>{approval.action_type}</Table.Td>
                    <Table.Td>{approval.risk_level}</Table.Td>
                    <Table.Td>{approval.status}</Table.Td>
                    <Table.Td>{approval.summary}</Table.Td>
                    <Table.Td>
                      <Group gap="xs" wrap="nowrap">
                        <Button
                          size="xs"
                          disabled={approval.status !== 'pending'}
                          onClick={() => approve.mutate(approval.id)}
                        >
                          Approve
                        </Button>
                        <Button
                          size="xs"
                          color="red"
                          variant="light"
                          disabled={approval.status !== 'pending'}
                          onClick={() => reject.mutate(approval.id)}
                        >
                          Reject
                        </Button>
                      </Group>
                    </Table.Td>
                  </Table.Tr>
                ))}
              </Table.Tbody>
            </Table>
          </div>
        </Paper>
      </StateView>
    </>
  );
}
